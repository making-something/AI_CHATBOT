const chatWindow = document.getElementById('chat-window');
const userInput = document.getElementById('user-input');
const sendButton = document.getElementById('send-button');
const clearHistoryButton = document.getElementById('clear-history-button');
const aiLoadingIndicator = document.getElementById('ai-loading-indicator');
const historySidebar = document.getElementById('history-sidebar');
const fileList = document.getElementById('file-list');
const noHistory = document.getElementById('no-history');
const prismThemeLink = document.getElementById('prism-theme-link');

// State tracker for the send button animation
let isSendButtonVisible = false;

// Calculate the necessary padding for the input field to avoid the button.
const BUTTON_SAFE_SPACE = '85px'; // Fixed value based on common button size.

// Function to set Prism theme based on system preference
function setPrismTheme() {
  // Check for dark mode preference
  if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    // Apply dark theme
    prismThemeLink.href = 'https://cdn.jsdelivr.net/npm/prismjs@1.29.0/themes/prism-tomorrow.min.css';
  } else {
    // Apply light theme
    prismThemeLink.href = 'https://cdn.jsdelivr.net/npm/prismjs@1.29.0/themes/prism-coy.min.css';
  }
}

// --- GSAP ANIMATION FOR SEND BUTTON AND INPUT PADDING ---
function handleInputAnimation() {
  const hasText = userInput.value.trim().length > 0;

  if (hasText && !isSendButtonVisible) {
    // SHOW BUTTON: Fade in and pop the button, and add padding to the input
    gsap.to(sendButton, {
      opacity: 1,
      scale: 1,
      duration: 0.2,
      ease: "power2.out",
      onComplete: () => {
        sendButton.style.pointerEvents = 'auto';
        isSendButtonVisible = true;
      }
    });

    // Add padding to the input field
    gsap.to(userInput, {
      paddingRight: BUTTON_SAFE_SPACE,
      duration: 0.2,
      ease: "power2.out"
    });

  } else if (!hasText && isSendButtonVisible) {
    // HIDE BUTTON: Fade out and shrink the button, and remove padding from the input
    gsap.to(sendButton, {
      opacity: 0,
      scale: 0.95,
      duration: 0.2,
      ease: "power2.in",
      onComplete: () => {
        sendButton.style.pointerEvents = 'none';
        isSendButtonVisible = false;
      }
    });

    // Reset padding on the input field (to its default 15px value)
    gsap.to(userInput, {
      paddingRight: '15px',
      duration: 0.2,
      ease: "power2.in"
    });
  }
  // Update disabled state 
  sendButton.disabled = !hasText;
}
// ------------------------------------

// --- GSAP ANIMATION FOR THINKING BOX ---
window.toggleThinking = function (button) {
  const box = button.nextElementSibling;
  const isHidden = gsap.getProperty(box, "height") === 0;

  if (isHidden) {
    // Animate open
    gsap.to(box, {
      height: "auto",
      opacity: 1,
      paddingTop: 10,
      paddingBottom: 10,
      duration: 0.3,
      ease: "power2.out",
      onComplete: () => {
        button.textContent = 'Hide Thinking';
      }
    });
  } else {
    // Animate close
    gsap.to(box, {
      height: 0,
      opacity: 0,
      paddingTop: 0,
      paddingBottom: 0,
      duration: 0.3,
      ease: "power2.in",
      onComplete: () => {
        button.textContent = 'Show Thinking';
      }
    });
  }
}
// ------------------------------------

// Function to dynamically resize the textarea
window.autoResize = function (textarea) {
  // Reset height to determine true scrollHeight
  textarea.style.height = 'auto';

  const style = window.getComputedStyle(textarea);
  const lineHeight = parseFloat(style.lineHeight);
  const paddingTop = parseFloat(style.paddingTop);
  const paddingBottom = parseFloat(style.paddingBottom);

  // Max height equivalent to 5 visible rows + padding
  const maxRows = 5;
  const maxHeight = (lineHeight * maxRows) + paddingTop + paddingBottom;

  // Apply new height
  const newHeight = textarea.scrollHeight;
  textarea.style.height = newHeight + 'px';

  // Handle max height and overflow
  if (newHeight > maxHeight) {
    textarea.style.height = maxHeight + 'px';
    textarea.style.overflowY = 'scroll';
    // When overflow is scroll, align the button to the bottom
    // The button is positioned absolutely relative to the container, 
    // so we need to adjust its vertical position using `align-self` on the button.
    sendButton.style.alignSelf = 'flex-end';
  } else {
    textarea.style.overflowY = 'hidden';
    // Otherwise, keep it centered (which is the default of the input area's `align-items: center;`)
    sendButton.style.alignSelf = 'center';
  }
  // Ensure the chat window scrolls to the bottom to keep the input in view
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

// Function to create a chat message element
function createMessageElement(isUser, content, id) {
  const container = document.createElement('div');
  container.className = `message-container ${isUser ? 'user-message-container' : 'ai-message-container'}`;
  container.id = id;

  const header = document.createElement('div');
  header.className = isUser ? 'user-message-header' : 'ai-message-header';
  header.textContent = isUser ? 'You' : 'Assistant';

  const bubble = document.createElement('div');
  bubble.className = `message-bubble ${isUser ? 'user-bubble' : 'ai-bubble'}`;

  if (!isUser) {
    const thinkingMatch = content.match(/<think>(.*?)<\/think>/s);
    let displayContent = content.replace(/<think>.*?<\/think>/s, '').trim();
    let thinkingContent = thinkingMatch ? thinkingMatch[1].trim() : null;

    // Use window.marked.parse to access the global marked function
    bubble.innerHTML = window.marked.parse(displayContent);

    if (thinkingContent) {
      const toggleDiv = document.createElement('div');
      toggleDiv.className = 'thinking-toggle';
      const button = document.createElement('button');
      button.textContent = 'Show Thinking';
      button.onclick = () => toggleThinking(button);

      const thinkingBox = document.createElement('div');
      thinkingBox.className = 'thinking-box';
      thinkingBox.textContent = thinkingContent;

      toggleDiv.appendChild(button);
      toggleDiv.appendChild(thinkingBox);
      container.appendChild(toggleDiv);
    }
  } else {
    bubble.textContent = content;
  }

  container.prepend(header);
  container.appendChild(bubble);

  chatWindow.insertBefore(container, aiLoadingIndicator);

  if (!isUser) {
    // Use window.Prism.highlightAllUnder to access the global Prism function
    window.Prism.highlightAllUnder(bubble);
  }

  return container;
}

// Function to add question to the sidebar
function addQuestionToSidebar(question, elementId) {
  if (noHistory) noHistory.remove();

  const listItem = document.createElement('li');
  const anchor = document.createElement('a');
  anchor.href = `#${elementId}`;
  anchor.textContent = question.substring(0, 50) + (question.length > 50 ? '...' : '');
  anchor.onclick = (e) => {
    e.preventDefault();
    document.getElementById(elementId).scrollIntoView({
      behavior: 'smooth'
    });
    document.querySelectorAll('#history-sidebar a').forEach(a => a.classList.remove('active'));
    anchor.classList.add('active');
  };
  listItem.appendChild(anchor);
  historySidebar.appendChild(listItem);
}

// Main Send Message Function
window.sendMessage = async function () {
  const question = userInput.value.trim();
  if (!question) return;

  // 1. Prepare UI
  const userMessageId = `msg-${Date.now()}-user`;
  createMessageElement(true, question, userMessageId);
  addQuestionToSidebar(question, userMessageId);

  userInput.value = '';
  // Reset input after sending and hide button
  autoResize(userInput);
  handleInputAnimation();

  // Disable buttons and show the loader
  sendButton.disabled = true;
  clearHistoryButton.disabled = true;
  userInput.disabled = true;
  aiLoadingIndicator.style.visibility = 'visible';

  chatWindow.scrollTop = chatWindow.scrollHeight;

  try {
    // 2. API Call (Replace with your actual API endpoint)
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        message: question
      })
    });

    const data = await response.json();

    // 3. Update UI with response
    if (data.success) {
      const aiMessageId = `msg-${Date.now()}-ai`;
      createMessageElement(false, data.answer, aiMessageId);
    } else {
      const errorMessage = `An error occurred: ${data.error || 'Unknown error'}`;
      createMessageElement(false, `**Error:** ${errorMessage}`, `msg-${Date.now()}-error`);
      console.error('Chat API Error:', data.error);
    }
  } catch (error) {
    const errorMessage = `A network error occurred: ${error.message}`;
    createMessageElement(false, `**Error:** ${errorMessage}`, `msg-${Date.now()}-network-error`);
    console.error('Fetch Error:', error);
  } finally {
    // 4. Final UI cleanup
    sendButton.disabled = false;
    clearHistoryButton.disabled = false;
    userInput.disabled = false;
    aiLoadingIndicator.style.visibility = 'hidden';
    chatWindow.scrollTop = chatWindow.scrollHeight;
  }
}

// Function to fetch and display knowledge base stats
async function fetchStats() {
  try {
    const response = await fetch('/api/stats');
    const data = await response.json();

    fileList.innerHTML = '';
    if (data.files && data.files.length > 0) {
      data.files.forEach(filename => {
        const listItem = document.createElement('li');
        const chunkCount = data.chunks_per_file[filename] || 0;
        const fileType = data.file_types[filename] || 'Unknown';

        listItem.textContent = filename;
        listItem.setAttribute('data-tooltip', `Chunks: ${chunkCount}\nType: ${fileType}`);

        fileList.appendChild(listItem);
      });
    } else {
      const listItem = document.createElement('li');
      listItem.textContent = 'No files loaded.';
      fileList.appendChild(listItem);
    }
  } catch (error) {
    console.error('Error fetching stats:', error);
    fileList.innerHTML = '<li>Error loading file list.</li>';
  }
}

// Function to clear chat history
window.clearChat = async function () {
  if (!confirm("Are you sure you want to clear the chat history?")) return;
  try {
    await fetch('/api/clear_history', {
      method: 'POST'
    });
    chatWindow.innerHTML = '';
    historySidebar.innerHTML = '<li id="no-history"><span>No questions yet.</span></li>';

    // Re-add the initial welcome message
    const welcomeContainer = document.createElement('div');
    welcomeContainer.className = 'message-container ai-message-container';
    welcomeContainer.innerHTML = `
            <div class="ai-message-header">Assistant</div>
            <div class="message-bubble ai-bubble">
                Hello! I'm your MarketMaya AI Trading Copilot. I can answer your questions based on the loaded trading strategy documents. Ask me anything about the **2-leg, 4-leg, 6-leg, multi-leg strategies, custom trade settings, charting bridge, indicators, or scalping**.
            </div>
        `;
    chatWindow.appendChild(welcomeContainer);

    // Manually re-add the loading indicator
    chatWindow.appendChild(aiLoadingIndicator);
    aiLoadingIndicator.style.visibility = 'hidden';

    chatWindow.scrollTop = chatWindow.scrollHeight;
  } catch (error) {
    console.error('Error clearing chat history:', error);
    alert('Failed to clear chat history.');
  }
}

// Event listener for Enter key to send message
userInput.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey && !sendButton.disabled) {
    e.preventDefault();
    sendMessage();
  }
});

// Initialize on load
document.addEventListener('DOMContentLoaded', () => {
  // *** Set theme immediately before any rendering happens ***
  setPrismTheme();

  autoResize(userInput);

  // Hide the button and set initial padding on load
  gsap.set(sendButton, {
    opacity: 0,
    scale: 0.95,
    pointerEvents: 'none'
  });
  gsap.set(userInput, {
    paddingRight: '15px'
  }); // Initial default padding
  sendButton.disabled = true;
  isSendButtonVisible = false;

  fetchStats();
});
