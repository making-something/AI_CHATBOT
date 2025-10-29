import getpass
from dotenv import load_dotenv
import os
from typing import List, TypedDict, Optional, Literal
from pathlib import Path
from langchain.chat_models import init_chat_model
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_ollama import ChatOllama
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langgraph.graph import START, END, StateGraph
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage
from langsmith import traceable
import json

load_dotenv()

# ============================================
# 1️⃣ Configuration & Setup
# ============================================

if not os.environ.get("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

# Initialize LLM and embeddings
llm = ChatOllama(model="gemma3:4b", validate_model_on_init=True)
# llm = init_chat_model(
#     "gemini-2.5-flash", model_provider="google_genai", temperature=0.2
# )
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vector_store = InMemoryVectorStore(embeddings)

# ============================================
# 2️⃣ State Definition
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
# 3️⃣ Knowledge Base Management
# ============================================


class KnowledgeBase:
    def __init__(self):
        self.loaded_files = []
        self.total_chunks = 0
        self.file_chunk_count = {}  # Track chunks per file
        self.file_types = {}  # Track file types

    def _get_file_type(self, file_path: str) -> str:
        """Determine file type from extension"""
        ext = Path(file_path).suffix.lower()
        type_map = {
            ".pdf": "PDF",
            ".txt": "Text",
            ".md": "Markdown",
            ".markdown": "Markdown",
        }
        return type_map.get(ext, "Unknown")

    @traceable
    def load_pdf(self, pdf_path: str):
        """Load a single PDF and add to vector store"""
        if not os.path.exists(pdf_path):
            print(f"❌ File not found: {pdf_path}")
            return False

        try:
            print(f"📄 Loading PDF: {pdf_path}")
            loader = PyPDFLoader(pdf_path)
            docs = loader.load()

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1500, chunk_overlap=200
            )
            splits = text_splitter.split_documents(docs)

            # Add metadata
            filename = os.path.basename(pdf_path)
            for i, doc in enumerate(splits):
                doc.metadata["source_file"] = filename
                doc.metadata["file_type"] = "PDF"
                doc.metadata["chunk_id"] = i
                doc.metadata["total_chunks"] = len(splits)

            vector_store.add_documents(splits)
            self.loaded_files.append(filename)
            self.total_chunks += len(splits)
            self.file_chunk_count[filename] = len(splits)
            self.file_types[filename] = "PDF"

            print(f"✅ Loaded {len(splits)} chunks from {filename}")
            return True

        except Exception as e:
            print(f"❌ Error loading {pdf_path}: {str(e)}")
            return False

    @traceable
    def load_text_file(self, file_path: str):
        """Load a TXT or Markdown file and add to vector store"""
        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_path}")
            return False

        try:
            file_type = self._get_file_type(file_path)
            print(f"📝 Loading {file_type}: {file_path}")

            # Use TextLoader for both TXT and Markdown
            loader = TextLoader(file_path, encoding="utf-8")
            docs = loader.load()

            # Use appropriate chunk size for text files
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1500,
                chunk_overlap=200,
                separators=["\n\n", "\n", ". ", " ", ""],  # Better for text/markdown
            )
            splits = text_splitter.split_documents(docs)

            # Add metadata
            filename = os.path.basename(file_path)
            for i, doc in enumerate(splits):
                doc.metadata["source_file"] = filename
                doc.metadata["file_type"] = file_type
                doc.metadata["chunk_id"] = i
                doc.metadata["total_chunks"] = len(splits)

            vector_store.add_documents(splits)
            self.loaded_files.append(filename)
            self.total_chunks += len(splits)
            self.file_chunk_count[filename] = len(splits)
            self.file_types[filename] = file_type

            print(f"✅ Loaded {len(splits)} chunks from {filename}")
            return True

        except Exception as e:
            print(f"❌ Error loading {file_path}: {str(e)}")
            return False

    @traceable
    def load_file(self, file_path: str):
        """Load any supported file type (PDF, TXT, Markdown)"""
        ext = Path(file_path).suffix.lower()

        if ext == ".pdf":
            return self.load_pdf(file_path)
        elif ext in [".txt", ".md", ".markdown"]:
            return self.load_text_file(file_path)
        else:
            print(f"❌ Unsupported file type: {ext}")
            print("   Supported types: .pdf, .txt, .md, .markdown")
            return False

    @traceable
    def load_multiple_files(self, file_paths: List[str]):
        """Load multiple files of any supported type into the knowledge base"""
        print("\n" + "=" * 60)
        print("📚 Loading Files into Knowledge Base")
        print("=" * 60 + "\n")

        success_count = 0
        for file_path in file_paths:
            if self.load_file(file_path):
                success_count += 1

        print("\n" + "=" * 60)
        print(f"✅ Successfully loaded {success_count}/{len(file_paths)} files")
        print(f"📊 Total chunks in knowledge base: {self.total_chunks}")
        print("=" * 60 + "\n")

    @traceable
    def load_from_directory(self, directory_path: str, extensions: List[str] = None):
        """Load all supported files from a directory

        Args:
            directory_path: Path to directory
            extensions: List of extensions to load (e.g., ['.pdf', '.txt', '.md'])
                       If None, loads all supported types
        """
        if not os.path.isdir(directory_path):
            print(f"❌ Directory not found: {directory_path}")
            return

        if extensions is None:
            extensions = [".pdf", ".txt", ".md", ".markdown"]

        all_files = []
        for ext in extensions:
            all_files.extend(Path(directory_path).glob(f"*{ext}"))

        if not all_files:
            print(f"❌ No supported files found in: {directory_path}")
            print(f"   Looking for: {', '.join(extensions)}")
            return

        file_paths = [str(f) for f in all_files]
        self.load_multiple_files(file_paths)

    @traceable
    def get_loaded_files(self):
        """Return list of loaded files"""
        return self.loaded_files

    @traceable
    def get_stats(self):
        """Return knowledge base statistics"""
        return {
            "total_files": len(self.loaded_files),
            "total_chunks": self.total_chunks,
            "files": self.loaded_files,
            "chunks_per_file": self.file_chunk_count,
            "file_types": self.file_types,
        }


# ============================================
# 4️⃣ Prompt Templates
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
4. **Be comprehensive**: Don't just use one document - look for complementary information across all sources
5. **Identify gaps**: If information is missing from all documents, state it clearly

**DO NOT DO STUFF:**
1. don't write which document are used to generate answer
2. don't say "provided document"
3. don't write which documents are used for information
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
# 5️⃣ Multi-Stage RAG Agent Functions
# ============================================


@traceable
def initial_retrieve(state: CopilotState):
    """Initial retrieval - cast a wide net"""
    print("🔍 Stage 1: Initial retrieval across all documents...")

    # Retrieve more documents initially
    retrieved_docs = vector_store.similarity_search(
        state["question"],
        k=10,  # Get more documents initially
    )

    # Group by source file
    sources = {}
    for doc in retrieved_docs:
        source = doc.metadata.get("source_file", "Unknown")
        if source not in sources:
            sources[source] = []
        sources[source].append(doc)

    print(
        f"  Found content from {len(sources)} document(s): {', '.join(sources.keys())}"
    )

    return {
        "context": retrieved_docs,
        "accumulated_context": retrieved_docs,
        "search_iteration": 1,
    }


@traceable
def decide_more_search(state: CopilotState):
    """Decide if we need to search more documents"""

    # Don't search more than 3 times
    if state["search_iteration"] >= 3:
        print("  ⛔ Max search iterations reached")
        return {"needs_more_search": False, "synthesis_complete": False}

    # Get unique source files
    source_files = list(
        set(
            [
                doc.metadata.get("source_file", "Unknown")
                for doc in state["accumulated_context"]
            ]
        )
    )

    # Preview context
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

        print(f"\n🤔 Search Decision (Iteration {state['search_iteration']}):")
        print(f"  Need more search: {needs_more}")
        print(f"  Reason: {decision.get('reason', 'N/A')}")

        return {"needs_more_search": needs_more, "synthesis_complete": False}
    except json.JSONDecodeError:
        # If parsing fails, don't search more
        return {"needs_more_search": False, "synthesis_complete": False}


@traceable
def additional_search(state: CopilotState):
    """Perform additional targeted search"""
    iteration = state["search_iteration"] + 1
    print(f"\n🔍 Stage {iteration}: Additional targeted search...")

    # Modify query to find different aspects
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

    for query in search_queries[:iteration]:  # Vary search per iteration
        docs = vector_store.similarity_search(query, k=5)
        for doc in docs:
            doc_id = (doc.metadata.get("source_file"), doc.metadata.get("chunk_id"))
            if doc_id not in existing_doc_ids:
                all_new_docs.append(doc)
                existing_doc_ids.add(doc_id)

    new_sources = set([doc.metadata.get("source_file") for doc in all_new_docs])
    print(f"  Found {len(all_new_docs)} new chunks from: {', '.join(new_sources)}")

    accumulated = state["accumulated_context"] + all_new_docs

    return {"accumulated_context": accumulated, "search_iteration": iteration}


@traceable
def synthesize_response(state: CopilotState):
    """Synthesize final response from all accumulated context"""
    print(
        f"\n✨ Synthesizing answer from {len(state['accumulated_context'])} chunks...\n"
    )

    # Group context by source file
    context_by_source = {}
    for doc in state["accumulated_context"]:
        source = doc.metadata.get("source_file", "Unknown")
        if source not in context_by_source:
            context_by_source[source] = []
        context_by_source[source].append(doc)

    # Format context with clear source separation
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

    # Create source summary
    source_summary = "\n".join(
        [
            f"- {source} ({docs[0].metadata.get('file_type', 'Unknown')}): {len(docs)} chunks"
            for source, docs in context_by_source.items()
        ]
    )

    # Format chat history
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

    # Add comprehensive source information
    answer = response.content
    answer += f"\n\n{'=' * 60}"
    answer += f"\n📚 **Information Sources** ({len(context_by_source)} documents):"
    for source, docs in context_by_source.items():
        file_type = docs[0].metadata.get("file_type", "Unknown")
        answer += f"\n  • {source} ({file_type}) - {len(docs)} relevant sections"
    answer += f"\n{'=' * 60}"

    return {"answer": answer, "synthesis_complete": True}


@traceable
def route_search_decision(
    state: CopilotState,
) -> Literal["additional_search", "synthesize"]:
    """Route based on search decision"""
    if state.get("needs_more_search", False):
        return "additional_search"
    return "synthesize"


# ============================================
# 6️⃣ Build Multi-Stage LangGraph
# ============================================


@traceable
def build_rag_graph():
    """Build the multi-stage RAG agent graph"""
    workflow = StateGraph(CopilotState)

    # Add nodes
    workflow.add_node("initial_retrieve", initial_retrieve)
    workflow.add_node("decide_search", decide_more_search)
    workflow.add_node("additional_search", additional_search)
    workflow.add_node("synthesize", synthesize_response)

    # Add edges
    workflow.add_edge(START, "initial_retrieve")
    workflow.add_edge("initial_retrieve", "decide_search")

    # Conditional routing after search decision
    workflow.add_conditional_edges(
        "decide_search",
        route_search_decision,
        {"additional_search": "additional_search", "synthesize": "synthesize"},
    )

    # After additional search, decide again
    workflow.add_edge("additional_search", "decide_search")

    # End after synthesis
    workflow.add_edge("synthesize", END)

    return workflow.compile()


# ============================================
# 7️⃣ Memory Management
# ============================================

session_histories = {}


@traceable
def get_session_history(session_id: str):
    if session_id not in session_histories:
        session_histories[session_id] = InMemoryChatMessageHistory()
    return session_histories[session_id]


# ============================================
# 8️⃣ Interactive Chat Interface
# ============================================


def display_header():
    """Display welcome header"""
    print("\n" + "=" * 70)
    print("🤖 MarketMaya AI Trading Copilot - Multi-Format RAG")
    print("=" * 70)
    print("\n✨ Features:")
    print("  • Supports PDF, TXT, and Markdown files")
    print("  • Searches across ALL loaded documents")
    print("  • Synthesizes information from multiple sources")
    print("  • Iterative search for comprehensive answers")
    print("\nCommands:")
    print("  'files' - Show loaded files")
    print("  'stats' - Show knowledge base statistics")
    print("  'clear' - Clear chat history")
    print("  'exit' - Quit the copilot")
    print("\n" + "=" * 70 + "\n")


@traceable
def chat(kb: KnowledgeBase):
    """Main chat interface"""
    display_header()

    if kb.total_chunks == 0:
        print("⚠️  Warning: No documents loaded in knowledge base!")
        print("The copilot may not be able to answer questions effectively.\n")
    else:
        print(
            f"✅ Knowledge base ready with {kb.total_chunks} chunks from {len(kb.loaded_files)} documents\n"
        )

    session_id = "user_session_1"
    graph = build_rag_graph()

    while True:
        question = input("You: ").strip()

        if not question:
            continue

        if question.lower() in {"exit", "quit"}:
            print("\n👋 Thank you for using MarketMaya AI Trading Copilot!")
            break

        if question.lower() == "files":
            stats = kb.get_stats()
            print(f"\n📚 Loaded Files ({stats['total_files']}):")
            for i, filename in enumerate(stats["files"], 1):
                file_type = stats["file_types"].get(filename, "Unknown")
                chunks = stats["chunks_per_file"].get(filename, 0)
                print(f"  {i}. {filename} ({file_type}) - {chunks} chunks")
            print()
            continue

        if question.lower() == "stats":
            stats = kb.get_stats()
            print(f"\n📊 Knowledge Base Statistics:")
            print(f"  Total Files: {stats['total_files']}")
            print(f"  Total Chunks: {stats['total_chunks']}")

            # Group by file type
            type_counts = {}
            for file_type in stats["file_types"].values():
                type_counts[file_type] = type_counts.get(file_type, 0) + 1

            print(f"\n  Files by type:")
            for file_type, count in type_counts.items():
                print(f"    • {file_type}: {count} file(s)")

            print(f"\n  Chunks per file:")
            for filename in stats["files"]:
                file_type = stats["file_types"].get(filename, "Unknown")
                chunks = stats["chunks_per_file"].get(filename, 0)
                print(f"    • {filename} ({file_type}): {chunks} chunks")
            print()
            continue

        if question.lower() == "clear":
            session_histories[session_id] = InMemoryChatMessageHistory()
            print("\n✅ Chat history cleared!\n")
            continue

        # Get chat history
        history = get_session_history(session_id)
        chat_messages = history.messages if hasattr(history, "messages") else []

        # Invoke graph with multi-stage search
        try:
            print("\n" + "=" * 70)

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

            # Display response
            print(f"\n🤖 Copilot:\n{result['answer']}\n")
            print("=" * 70 + "\n")

            # Update history
            history.add_message(HumanMessage(content=question))
            history.add_message(AIMessage(content=result["answer"]))

        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")
            print("Please try rephrasing your question.\n")


# ============================================
# 9️⃣ Main Entry Point
# ============================================


def main():
    """Main function to initialize and run the copilot"""
    kb = KnowledgeBase()

    # Option 1: Load specific files (any supported format)
    files = [
        # "/home/suresh/codelang/typst/Multiicon/target/scalping strategy.pdf",
        # Add TXT and Markdown files here:
        "/home/suresh/MULTIICON/aditya/2leg_strategy.md",
        "/home/suresh/MULTIICON/aditya/4leg_strategy.md",
        "/home/suresh/MULTIICON/aditya/6leg_strategy.md",
        "/home/suresh/MULTIICON/aditya/charting_bridge.md",
        "/home/suresh/MULTIICON/aditya/custom_trade.md",
        "/home/suresh/MULTIICON/aditya/indicator.md",
        "/home/suresh/MULTIICON/aditya/scalping.md",
        "/home/suresh/MULTIICON/aditya/multi_leg_strategy.md",
    ]

    existing_files = [f for f in files if os.path.exists(f)]

    if existing_files:
        kb.load_multiple_files(existing_files)

    # Option 2: Load all supported files from a directory
    # Uncomment to use:
    # kb.load_from_directory("/path/to/your/documents")

    # Option 3: Load specific file types from a directory
    # Uncomment to use:
    # kb.load_from_directory("/path/to/your/documents", extensions=['.pdf', '.md'])

    if kb.total_chunks == 0:
        print("\n⚠️  No files found. Please update the file paths or directory.")
        print("Supported formats: PDF (.pdf), Text (.txt), Markdown (.md, .markdown)")
        print(
            "You can still start the chat, but the copilot won't have knowledge to reference.\n"
        )
        response = input("Continue anyway? (y/n): ").strip().lower()
        if response != "y":
            print("Exiting...")
            return

    # Start chat interface
    chat(kb)


if __name__ == "__main__":
    main()
