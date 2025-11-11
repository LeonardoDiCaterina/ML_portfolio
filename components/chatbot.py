import streamlit as st # type: ignore
import streamlit.components.v1 as components # type: ignore

def render_chatbot(current_language=None):
    # Use st.components to inject the chatbot into the page reliably
    components.html("""
    <div id="chatbot-container"></div>
    <script>
    // Only inject once per session
    if (!parent.window.copilotChatInjected) {
        parent.window.copilotChatInjected = true;
        
        // Define all functions in parent window first
        parent.window.toggleChat = function() {
            const chat = parent.document.getElementById('chat-window');
            if (chat && chat.classList.contains('show')) {
                chat.classList.remove('show');
            } else if (chat) {
                chat.classList.add('show');
                setTimeout(function() {
                    const msgDiv = parent.document.getElementById('chat-messages');
                    if(msgDiv) msgDiv.scrollTop = msgDiv.scrollHeight;
                    const input = parent.document.getElementById('chat-input');
                    if(input) input.focus();
                }, 100);
            }
        };

        parent.window.closeChat = function() {
            const chat = parent.document.getElementById('chat-window');
            if (chat) chat.classList.remove('show');
        };

        parent.window.sendMsg = function() {
            const input = parent.document.getElementById('chat-input');
            if (!input) return;
            
            const msg = input.value.trim();
            if(msg) {
                const chatDiv = parent.document.getElementById('chat-messages');
                if (chatDiv) {
                    chatDiv.innerHTML += `<div><b>🧑‍💻</b> ${msg}</div>`;
                    chatDiv.innerHTML += `<div><b>🤖</b> Thanks for your message! This chatbot will be connected to Leonardo's portfolio AI soon.</div>`;
                    chatDiv.scrollTop = chatDiv.scrollHeight;
                }
                input.value = "";
            }
        };
        
        // Inject CSS into parent document
        const style = parent.document.createElement('style');
        style.innerHTML = `
        #floating-chat-btn {
            position: fixed !important;
            bottom: 32px !important;
            right: 32px !important;
            z-index: 999999 !important;
            background: #fff !important;
            border: 2px solid #32d74b !important;
            border-radius: 50% !important;
            width: 64px !important;
            height: 64px !important;
            box-shadow: 0 4px 16px rgba(0,0,0,0.15) !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            font-size: 2rem !important;
            cursor: pointer !important;
            transition: box-shadow 0.2s !important;
        }
        #floating-chat-btn:hover {
            box-shadow: 0 8px 32px rgba(50,215,75,0.25) !important;
        }
        #chat-window {
            position: fixed !important;
            bottom: 110px !important;
            right: 32px !important;
            width: 340px !important;
            max-width: 90vw !important;
            background: #181818 !important;
            color: #32d74b !important;
            border: 2px solid #32d74b !important;
            border-radius: 16px !important;
            box-shadow: 0 8px 32px rgba(0,0,0,0.25) !important;
            z-index: 999999 !important;
            display: none !important;
            flex-direction: column !important;
        }
        #chat-window.show {
            display: flex !important;
        }
        #chat-header {
            padding: 12px 16px !important;
            border-bottom: 1px solid #32d74b !important;
            font-weight: bold !important;
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
        }
        #chat-messages {
            padding: 12px 16px !important;
            height: 180px !important;
            overflow-y: auto !important;
            font-size: 0.9rem !important;
            line-height: 1.4 !important;
        }
        #chat-messages div {
            margin-bottom: 8px !important;
        }
        #chat-input-bar {
            display: flex !important;
            border-top: 1px solid #32d74b !important;
            padding: 8px !important;
            background: #111 !important;
            border-radius: 0 0 14px 14px !important;
        }
        #chat-input-bar input {
            flex: 1 !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 8px !important;
            font-size: 1rem !important;
            background: #222 !important;
            color: #32d74b !important;
            outline: none !important;
        }
        #chat-input-bar button {
            margin-left: 8px !important;
            background: #32d74b !important;
            color: #111 !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 8px 14px !important;
            font-weight: bold !important;
            cursor: pointer !important;
        }
        #chat-input-bar button:hover {
            background: #28c63f !important;
        }
        `;
        parent.document.head.appendChild(style);

        // Create floating button in parent document
        const btn = parent.document.createElement('div');
        btn.id = 'floating-chat-btn';
        btn.innerHTML = '💬';
        btn.addEventListener('click', parent.window.toggleChat);
        parent.document.body.appendChild(btn);

        // Create chat window in parent document
        const chatWin = parent.document.createElement('div');
        chatWin.id = 'chat-window';
        chatWin.innerHTML = `
            <div id="chat-header">
                <span>💬 AI Assistant</span>
                <span style="cursor:pointer;" id="close-chat-btn">✕</span>
            </div>
            <div id="chat-messages">
                <div><b>🤖</b> Hi! 👋 Ask me anything about Leonardo's portfolio.</div>
            </div>
            <div id="chat-input-bar">
                <input type="text" id="chat-input" placeholder="Type your message..." autocomplete="off"/>
                <button id="send-chat-btn">Send</button>
            </div>
        `;
        parent.document.body.appendChild(chatWin);

        // Add event listeners properly
        const closeBtn = parent.document.getElementById('close-chat-btn');
        if (closeBtn) closeBtn.addEventListener('click', parent.window.closeChat);
        
        const sendBtn = parent.document.getElementById('send-chat-btn');
        if (sendBtn) sendBtn.addEventListener('click', parent.window.sendMsg);
        
        const chatInput = parent.document.getElementById('chat-input');
        if (chatInput) {
            chatInput.addEventListener('keypress', function(event) {
                if (event.key === 'Enter') {
                    parent.window.sendMsg();
                }
            });
        }
    }
    </script>
    """, height=0)