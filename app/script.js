const API_URL = "http://127.0.0.1:5000/chat";

const chatMessages = document.getElementById("chatMessages");
const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const promptChips = document.querySelectorAll(".prompt-chip");
const sendButton = chatForm.querySelector("button[type='submit']");
let isWaiting = false;   // prevents sending a second question while one is pending

function appendMessage(text, sender) {
    const msgDiv = document.createElement("div");
    msgDiv.classList.add("message", sender === "user" ? "user-message" : "bot-message");
    msgDiv.textContent = text;
    chatMessages.appendChild(msgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    return msgDiv;
}

async function sendQuestion(text) {
    if (isWaiting) return;
    isWaiting = true;
    sendButton.disabled = true;

    // 1. Show the user's message
    appendMessage(text, "user");

    // 2. Show a temporary "Thinking..." bubble while waiting for the LLM
    const loadingBubble = appendMessage("Thinking...", "bot");

    if (!API_URL) {
        loadingBubble.textContent = "Backend URL is not configured yet.";
        chatMessages.scrollTop = chatMessages.scrollHeight;
        isWaiting = false;
        sendButton.disabled = false;
        return;
    }

    try {
        // 3. Send the question to the Python backend
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: text })
        });

        // The server sends a JSON {"reply": ...} even for 400/500, so read it first
        const data = await response.json().catch(() => ({}));

        if (!response.ok && !data.reply) {
            throw new Error(`Server error: ${response.status}`);
        }

        // 4. Replace "Thinking..." with the actual bot reply
        loadingBubble.textContent = data.reply || data.answer || "No response received from server.";
    } catch (error) {
        console.error("Chat API error:", error);
        loadingBubble.textContent = "Sorry, I couldn't reach the backend server. Please make sure the server is running.";
    }

    isWaiting = false;
    sendButton.disabled = false;
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Handle quick-prompt buttons
promptChips.forEach((chip) => {
    chip.addEventListener("click", () => {
        sendQuestion(chip.dataset.question);
    });
});

// Handle form submission
chatForm.addEventListener("submit", function (e) {
    e.preventDefault();
    const text = userInput.value.trim();
    if (!text) return;

    userInput.value = "";
    sendQuestion(text);
});
