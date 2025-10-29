import getpass
from dotenv import load_dotenv
import os
from typing import List, TypedDict, Optional, Literal
from pathlib import Path
from langchain.chat_models import init_chat_model
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langgraph.graph import START, END, StateGraph
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_ollama import ChatOllama
from langchain_cerebras import ChatCerebras
from langchain_core.messages import HumanMessage, AIMessage
from langsmith import traceable
import json
import hashlib
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import secrets

load_dotenv()

# ============================================
# Flask App Setup
# ============================================

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
CORS(app)

# ============================================
# Configuration & Setup
# ============================================

# if not os.environ.get("GOOGLE_API_KEY"):
#     os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

llm = ChatCerebras(
    model="qwen-3-32b",
)
# llm = ChatOllama(model="gemma3:4b", validate_model_on_init=True)
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

PERSIST_DIRECTORY = "./chroma_db"

# ============================================
# State Definition
# ============================================


class CopilotState(TypedDict):
    question: str
    context: List[Document]
    answer: str
    chat_history: List
    needs_more_search: bool
    search_iteration: int
    accumulated_context: List[Document]
    synthesis_complete: bool


# ============================================
# Knowledge Base Management
# ============================================


class KnowledgeBase:
    def __init__(self, persist_directory: str = PERSIST_DIRECTORY):
        self.persist_directory = persist_directory
        self.metadata_file = os.path.join(persist_directory, "metadata.json")

        os.makedirs(persist_directory, exist_ok=True)

        self.vector_store = Chroma(
            persist_directory=persist_directory,
            embedding_function=embeddings,
            collection_name="documents",
        )

        self.metadata = self._load_metadata()

        self.loaded_files = list(self.metadata.get("files", {}).keys())
        self.total_chunks = self.metadata.get("total_chunks", 0)
        self.file_chunk_count = self.metadata.get("file_chunk_count", {})
        self.file_types = self.metadata.get("file_types", {})
        self.file_hashes = self.metadata.get("file_hashes", {})

        print(f"📦 Loaded existing knowledge base from: {persist_directory}")
        if self.loaded_files:
            print(f"   Found {len(self.loaded_files)} previously loaded files")

    def _load_metadata(self) -> dict:
        if os.path.exists(self.metadata_file):
            try:
                with open(self.metadata_file, "r") as f:
                    return json.load(f)
            except Exception as e:
                print(f"⚠️  Error loading metadata: {e}")
                return {}
        return {}

    def _save_metadata(self):
        metadata = {
            "files": {
                filename: {
                    "chunks": self.file_chunk_count.get(filename, 0),
                    "type": self.file_types.get(filename, "Unknown"),
                    "hash": self.file_hashes.get(filename, ""),
                    "last_updated": datetime.now().isoformat(),
                }
                for filename in self.loaded_files
            },
            "total_chunks": self.total_chunks,
            "file_chunk_count": self.file_chunk_count,
            "file_types": self.file_types,
            "file_hashes": self.file_hashes,
            "last_modified": datetime.now().isoformat(),
        }

        with open(self.metadata_file, "w") as f:
            json.dump(metadata, f, indent=2)

    def _calculate_file_hash(self, file_path: str) -> str:
        sha256_hash = hashlib.sha256()
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()

    def _is_file_changed(self, file_path: str, filename: str) -> bool:
        if filename not in self.file_hashes:
            return True
        current_hash = self._calculate_file_hash(file_path)
        return current_hash != self.file_hashes[filename]

    def _get_file_type(self, file_path: str) -> str:
        ext = Path(file_path).suffix.lower()
        type_map = {
            ".pdf": "PDF",
            ".txt": "Text",
            ".md": "Markdown",
            ".markdown": "Markdown",
        }
        return type_map.get(ext, "Unknown")

    def _remove_file_from_store(self, filename: str):
        try:
            results = self.vector_store.get(where={"source_file": filename})
            if results and results["ids"]:
                self.vector_store.delete(ids=results["ids"])
                print(f"   🗑️  Removed old version of {filename}")
        except Exception as e:
            print(f"   ⚠️  Error removing old documents: {e}")

    def load_pdf(self, pdf_path: str, force_reload: bool = False):
        if not os.path.exists(pdf_path):
            return False, f"File not found: {pdf_path}"

        filename = os.path.basename(pdf_path)

        if not force_reload and filename in self.loaded_files:
            if not self._is_file_changed(pdf_path, filename):
                return True, f"{filename} already loaded and unchanged"
            else:
                self._remove_file_from_store(filename)
                self.total_chunks -= self.file_chunk_count.get(filename, 0)

        try:
            loader = PyPDFLoader(pdf_path)
            docs = loader.load()

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1500, chunk_overlap=200
            )
            splits = text_splitter.split_documents(docs)

            file_hash = self._calculate_file_hash(pdf_path)

            for i, doc in enumerate(splits):
                doc.metadata["source_file"] = filename
                doc.metadata["file_type"] = "PDF"
                doc.metadata["chunk_id"] = i
                doc.metadata["total_chunks"] = len(splits)
                doc.metadata["file_hash"] = file_hash

            self.vector_store.add_documents(splits)

            if filename not in self.loaded_files:
                self.loaded_files.append(filename)

            self.total_chunks += len(splits)
            self.file_chunk_count[filename] = len(splits)
            self.file_types[filename] = "PDF"
            self.file_hashes[filename] = file_hash

            self._save_metadata()

            return True, f"Loaded {len(splits)} chunks from {filename}"

        except Exception as e:
            return False, f"Error loading {pdf_path}: {str(e)}"

    def load_text_file(self, file_path: str, force_reload: bool = False):
        if not os.path.exists(file_path):
            return False, f"File not found: {file_path}"

        filename = os.path.basename(file_path)
        file_type = self._get_file_type(file_path)

        if not force_reload and filename in self.loaded_files:
            if not self._is_file_changed(file_path, filename):
                return True, f"{filename} already loaded and unchanged"
            else:
                self._remove_file_from_store(filename)
                self.total_chunks -= self.file_chunk_count.get(filename, 0)

        try:
            loader = TextLoader(file_path, encoding="utf-8")
            docs = loader.load()

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1500,
                chunk_overlap=200,
                separators=["\n\n", "\n", ". ", " ", ""],
            )
            splits = text_splitter.split_documents(docs)

            file_hash = self._calculate_file_hash(file_path)

            for i, doc in enumerate(splits):
                doc.metadata["source_file"] = filename
                doc.metadata["file_type"] = file_type
                doc.metadata["chunk_id"] = i
                doc.metadata["total_chunks"] = len(splits)
                doc.metadata["file_hash"] = file_hash

            self.vector_store.add_documents(splits)

            if filename not in self.loaded_files:
                self.loaded_files.append(filename)

            self.total_chunks += len(splits)
            self.file_chunk_count[filename] = len(splits)
            self.file_types[filename] = file_type
            self.file_hashes[filename] = file_hash

            self._save_metadata()

            return True, f"Loaded {len(splits)} chunks from {filename}"

        except Exception as e:
            return False, f"Error loading {file_path}: {str(e)}"

    def load_file(self, file_path: str, force_reload: bool = False):
        ext = Path(file_path).suffix.lower()

        if ext == ".pdf":
            return self.load_pdf(file_path, force_reload)
        elif ext in [".txt", ".md", ".markdown"]:
            return self.load_text_file(file_path, force_reload)
        else:
            return False, f"Unsupported file type: {ext}"

    def load_multiple_files(self, file_paths: List[str], force_reload: bool = False):
        results = []
        for file_path in file_paths:
            success, message = self.load_file(file_path, force_reload)
            results.append(
                {
                    "file": os.path.basename(file_path),
                    "success": success,
                    "message": message,
                }
            )
        return results

    def get_stats(self):
        return {
            "total_files": len(self.loaded_files),
            "total_chunks": self.total_chunks,
            "files": self.loaded_files,
            "chunks_per_file": self.file_chunk_count,
            "file_types": self.file_types,
            "persist_directory": self.persist_directory,
        }


# ============================================
# Prompt Templates
# ============================================

SEARCH_DECISION_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a search decision agent. Analyze if the current context is sufficient to answer the question comprehensively.

Current question: {question}
Search iteration: {iteration}
Number of context documents: {num_docs}
Source files found: {source_files}

Context preview:
{context_preview}

Analyze:
1. Does the context contain enough information from MULTIPLE sources if needed?
2. Are there gaps that might be filled by searching different documents?
3. Would additional search improve the answer quality?

Return JSON:
{{
    "needs_more_search": true/false,
    "reason": "explanation",
    "suggested_search_terms": ["term1", "term2"] or null
}}

Stop searching if:
- Sufficient information is available from multiple sources
- Already searched 3 times
- Context covers the question adequately""",
        ),
        ("human", "Should I search more?"),
    ]
)

SYNTHESIS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are MarketMaya AI Trading Copilot. Your task is to synthesize information from MULTIPLE documents (PDF, Text, Markdown) to provide comprehensive answers.

**CRITICAL INSTRUCTIONS:**
1. **SYNTHESIZE across documents**: Combine information from all relevant sources
2. **Cross-reference**: When multiple documents mention the same topic, integrate their perspectives
3. **Be comprehensive**: Don't just use one document - look for complementary information across all sources
4. **Identify gaps**: If information is missing from all documents, state it clearly

**DO NOT:**
1. Write which documents are used to generate answer
2. Say "provided document"
3. Write which documents are used for information

**Available Context from Multiple Documents:**
{context}

**Source Documents in Context:**
{source_summary}

**Recent Chat History:**
{chat_history}

**Your Task:**
Answer the question by synthesizing information from ALL relevant documents. If multiple documents discuss the topic:
- Compare and contrast their information
- Highlight agreements and differences
- Provide a unified, comprehensive answer

If only one document is relevant, use it but mention that other documents don't cover this topic.
If NO documents contain relevant information, say so clearly.""",
        ),
        ("human", "{question}"),
    ]
)

# ============================================
# RAG Agent Functions
# ============================================


def initial_retrieve(state: CopilotState, vector_store):
    retrieved_docs = vector_store.similarity_search(state["question"], k=10)

    return {
        "context": retrieved_docs,
        "accumulated_context": retrieved_docs,
        "search_iteration": 1,
    }


def decide_more_search(state: CopilotState):
    if state["search_iteration"] >= 3:
        return {"needs_more_search": False, "synthesis_complete": False}

    source_files = list(
        set(
            [
                doc.metadata.get("source_file", "Unknown")
                for doc in state["accumulated_context"]
            ]
        )
    )

    context_preview = "\n".join(
        [
            f"[{doc.metadata.get('source_file')}]: {doc.page_content[:200]}..."
            for doc in state["accumulated_context"][:3]
        ]
    )

    messages = SEARCH_DECISION_PROMPT.format_messages(
        question=state["question"],
        iteration=state["search_iteration"],
        num_docs=len(state["accumulated_context"]),
        source_files=", ".join(source_files),
        context_preview=context_preview,
    )

    response = llm.invoke(messages)

    try:
        decision = json.loads(response.content)
        needs_more = decision.get("needs_more_search", False)
        return {"needs_more_search": needs_more, "synthesis_complete": False}
    except json.JSONDecodeError:
        return {"needs_more_search": False, "synthesis_complete": False}


def additional_search(state: CopilotState, vector_store):
    iteration = state["search_iteration"] + 1

    search_queries = [
        state["question"],
        f"details about {state['question']}",
        f"how to {state['question']}",
    ]

    all_new_docs = []
    existing_doc_ids = set(
        [
            (doc.metadata.get("source_file"), doc.metadata.get("chunk_id"))
            for doc in state["accumulated_context"]
        ]
    )

    for query in search_queries[:iteration]:
        docs = vector_store.similarity_search(query, k=5)
        for doc in docs:
            doc_id = (doc.metadata.get("source_file"), doc.metadata.get("chunk_id"))
            if doc_id not in existing_doc_ids:
                all_new_docs.append(doc)
                existing_doc_ids.add(doc_id)

    accumulated = state["accumulated_context"] + all_new_docs

    return {"accumulated_context": accumulated, "search_iteration": iteration}


def synthesize_response(state: CopilotState):
    context_by_source = {}
    for doc in state["accumulated_context"]:
        source = doc.metadata.get("source_file", "Unknown")
        if source not in context_by_source:
            context_by_source[source] = []
        context_by_source[source].append(doc)

    formatted_context = []
    for source, docs in context_by_source.items():
        file_type = docs[0].metadata.get("file_type", "Unknown")
        formatted_context.append(f"\n{'=' * 60}")
        formatted_context.append(f"SOURCE: {source} ({file_type})")
        formatted_context.append(f"{'=' * 60}")
        for i, doc in enumerate(docs, 1):
            formatted_context.append(f"\n[Chunk {i} from {source}]")
            formatted_context.append(doc.page_content)

    context_text = "\n".join(formatted_context)

    source_summary = "\n".join(
        [
            f"- {source} ({docs[0].metadata.get('file_type', 'Unknown')}): {len(docs)} chunks"
            for source, docs in context_by_source.items()
        ]
    )

    chat_history = ""
    if state.get("chat_history"):
        for msg in state["chat_history"][-6:]:
            if isinstance(msg, HumanMessage):
                chat_history += f"User: {msg.content}\n"
            elif isinstance(msg, AIMessage):
                chat_history += f"Assistant: {msg.content}\n"

    messages = SYNTHESIS_PROMPT.format_messages(
        question=state["question"],
        context=context_text,
        source_summary=source_summary,
        chat_history=chat_history,
    )

    response = llm.invoke(messages)

    answer = response.content

    return {"answer": answer, "synthesis_complete": True}


def route_search_decision(
    state: CopilotState,
) -> Literal["additional_search", "synthesize"]:
    if state.get("needs_more_search", False):
        return "additional_search"
    return "synthesize"


def build_rag_graph(kb: KnowledgeBase):
    workflow = StateGraph(CopilotState)

    workflow.add_node(
        "initial_retrieve", lambda state: initial_retrieve(state, kb.vector_store)
    )
    workflow.add_node("decide_search", decide_more_search)
    workflow.add_node(
        "additional_search", lambda state: additional_search(state, kb.vector_store)
    )
    workflow.add_node("synthesize", synthesize_response)

    workflow.add_edge(START, "initial_retrieve")
    workflow.add_edge("initial_retrieve", "decide_search")

    workflow.add_conditional_edges(
        "decide_search",
        route_search_decision,
        {"additional_search": "additional_search", "synthesize": "synthesize"},
    )

    workflow.add_edge("additional_search", "decide_search")
    workflow.add_edge("synthesize", END)

    return workflow.compile()


# ============================================
# Session Management
# ============================================

session_histories = {}


def get_session_history(session_id: str):
    if session_id not in session_histories:
        session_histories[session_id] = InMemoryChatMessageHistory()
    return session_histories[session_id]


# ============================================
# Initialize Global Objects
# ============================================

kb = KnowledgeBase()
graph = build_rag_graph(kb)

# Load initial files
files = [
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\2leg_strategy.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\4leg_strategy.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\6leg_strategy.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\charting_bridge.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\custom_trade.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\indicator.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\scalping.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\strategy\multi_leg_strategy.md",
    r"C:\Users\Aditya Vadodariya\Desktop\MULTIICON\copilot\docement_part\marketmaya_userguide_firstDraft.md",
]


existing_files = [f for f in files if os.path.exists(f)]
if existing_files:
    kb.load_multiple_files(existing_files, force_reload=False)

# ============================================
# Flask Routes
# ============================================


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.json
        question = data.get("message", "").strip()

        if not question:
            return jsonify({"error": "Empty message"}), 400

        # Get or create session ID
        if "session_id" not in session:
            session["session_id"] = secrets.token_hex(8)

        session_id = session["session_id"]
        history = get_session_history(session_id)
        chat_messages = history.messages if hasattr(history, "messages") else []

        # Invoke RAG graph
        result = graph.invoke(
            {
                "question": question,
                "context": [],
                "answer": "",
                "chat_history": chat_messages,
                "needs_more_search": False,
                "search_iteration": 0,
                "accumulated_context": [],
                "synthesis_complete": False,
            }
        )

        # Update history
        history.add_message(HumanMessage(content=question))
        history.add_message(AIMessage(content=result["answer"]))

        return jsonify({"answer": result["answer"], "success": True})

    except Exception as e:
        return jsonify({"error": str(e), "success": False}), 500


@app.route("/api/stats", methods=["GET"])
def stats():
    try:
        stats_data = kb.get_stats()
        return jsonify(stats_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/clear_history", methods=["POST"])
def clear_history():
    try:
        if "session_id" in session:
            session_id = session["session_id"]
            session_histories[session_id] = InMemoryChatMessageHistory()
        return jsonify({"success": True, "message": "Chat history cleared"})
    except Exception as e:
        return jsonify({"error": str(e), "success": False}), 500


# ============================================
# Main Entry Point
# ============================================

if __name__ == "__main__":
    # Create templates directory if it doesn't exist
    os.makedirs("templates", exist_ok=True)

    print("\n" + "=" * 70)
    print("🚀 MarketMaya AI Trading Copilot - Web UI")
    print("=" * 70)
    print(f"📊 Loaded {kb.total_chunks} chunks from {len(kb.loaded_files)} documents")
    print("🌐 Starting server at http://localhost:5000")
    print("=" * 70 + "\n")

    app.run(debug=True, host="0.0.0.0", port=5000)
