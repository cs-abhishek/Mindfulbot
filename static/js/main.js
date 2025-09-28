document.addEventListener('DOMContentLoaded', () => {
    const chatBox = document.getElementById('chat-box');
    const userInput = document.getElementById('user-input');
    const sendButton = document.getElementById('send-button');
    const welcomeMessage = document.getElementById('welcome-message');
    const quickButtons = document.querySelectorAll('.quick-btn');
    const crisisModal = document.getElementById('crisis-modal');
    const closeModal = document.getElementById('close-modal');

    // Initialize app
    init();

    function init() {
        // Event listeners
        sendButton.addEventListener('click', sendMessage);
        userInput.addEventListener('keypress', handleKeyPress);
        
        // Quick start buttons
        quickButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                const message = btn.getAttribute('data-message');
                hideWelcomeMessage();
                sendMessageWithText(message);
            });
        });

        // Modal event listeners
        closeModal.addEventListener('click', closeCrisisModal);
        crisisModal.addEventListener('click', (e) => {
            if (e.target === crisisModal) {
                closeCrisisModal();
            }
        });

        // Focus input
        userInput.focus();
    }

    function handleKeyPress(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    }

    function sendMessage() {
        const message = userInput.value.trim();
        if (message === '') return;

        hideWelcomeMessage();
        sendMessageWithText(message);
        userInput.value = '';
    }

    function sendMessageWithText(message) {
        appendMessage(message, 'user');
        showTypingIndicator();

        fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message }),
        })
        .then(response => response.json())
        .then(data => {
            removeTypingIndicator();
            appendMessage(data.response, 'bot');
            
            // Check if response contains crisis keywords
            if (containsCrisisContent(data.response)) {
                setTimeout(() => showCrisisModal(), 1000);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            removeTypingIndicator();
            appendMessage('I apologize, but I\'m having trouble connecting right now. Please try again in a moment. If you\'re in crisis, please contact 988 immediately.', 'bot');
        });

        // Re-focus input for better UX
        setTimeout(() => userInput.focus(), 100);
    }

    function appendMessage(message, sender) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message', sender);

        const contentElement = document.createElement('div');
        contentElement.classList.add('message-content');
        
        // Handle multiline messages and formatting
        if (message.includes('\n') || message.includes('🌟') || message.includes('🚨')) {
            contentElement.innerHTML = formatMessage(message);
        } else {
            contentElement.textContent = message;
        }

        messageElement.appendChild(contentElement);
        chatBox.appendChild(messageElement);

        // Smooth scroll to bottom
        chatBox.scrollTo({
            top: chatBox.scrollHeight,
            behavior: 'smooth'
        });
    }

    function formatMessage(message) {
        return message
            .replace(/\n/g, '<br>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/🌟\s\*\*(.*?)\*\*/g, '<div style="margin: 0.5rem 0; font-weight: 600; color: #667eea;">🌟 $1</div>')
            .replace(/🚨\s(.*?):/g, '<div style="margin: 0.5rem 0; font-weight: 600; color: #e53030;">🚨 $1:</div>')
            .replace(/- (.*?)(?=\n|$)/g, '<div style="margin: 0.25rem 0 0.25rem 1rem;">• $1</div>');
    }

    function showTypingIndicator() {
        const typingIndicator = document.createElement('div');
        typingIndicator.classList.add('message', 'bot', 'typing-indicator');
        typingIndicator.innerHTML = '<div class="message-content"><span></span><span></span><span></span></div>';
        chatBox.appendChild(typingIndicator);
        
        chatBox.scrollTo({
            top: chatBox.scrollHeight,
            behavior: 'smooth'
        });
    }

    function removeTypingIndicator() {
        const typingIndicator = document.querySelector('.typing-indicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
    }

    function hideWelcomeMessage() {
        if (welcomeMessage && welcomeMessage.style.display !== 'none') {
            welcomeMessage.style.opacity = '0';
            welcomeMessage.style.transform = 'translateY(-20px)';
            setTimeout(() => {
                welcomeMessage.style.display = 'none';
            }, 300);
        }
    }

    function containsCrisisContent(message) {
        const crisisKeywords = ['988', 'crisis', 'suicide prevention', 'emergency'];
        return crisisKeywords.some(keyword => 
            message.toLowerCase().includes(keyword.toLowerCase())
        );
    }

    function showCrisisModal() {
        crisisModal.style.display = 'block';
        document.body.style.overflow = 'hidden';
    }

    function closeCrisisModal() {
        crisisModal.style.display = 'none';
        document.body.style.overflow = 'auto';
    }

    // Auto-resize input (future enhancement)
    function autoResizeInput() {
        userInput.style.height = 'auto';
        userInput.style.height = Math.min(userInput.scrollHeight, 120) + 'px';
    }

    // Keyboard shortcuts
    document.addEventListener('keydown', (e) => {
        // Escape key closes modal
        if (e.key === 'Escape' && crisisModal.style.display === 'block') {
            closeCrisisModal();
        }
        
        // Focus input with Ctrl/Cmd + /
        if ((e.ctrlKey || e.metaKey) && e.key === '/') {
            e.preventDefault();
            userInput.focus();
        }
    });
});
