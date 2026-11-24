# CSC649-Badminton_Expert_Chatbot

## 🎨 Frontend Blueprint & Workflow

The frontend is built with **HTML5**, **CSS3**, and **JavaScript** inside `app/`, communicating with the Python backend via a JSON REST API.
### 1. UI Layout Wireframe

```text
+---------------------------------------------------------------+
|  [HEADER]  🏸 Badminton Expert Chatbot (CSC649)               |
+---------------------------------------------------------------+
|                                                               |
|  [CHAT DISPLAY AREA - Scrollable Window]                      |
|                                                               |
|   +---------------------------------------+                   |
|   | [Bot]: Hello! Ask me anything about   |                   |
|   |        badminton rules, grip, or tips.|                   |
|   +---------------------------------------+                   |
|                                                               |
|                   +---------------------------------------+   |
|                   | [User]: How do I improve my smash?    |   |
|                   +---------------------------------------+   |
|                                                               |
|   +---------------------------------------+                   |
|   | [Bot]: Focus on pronating your forearm|                   |
|   |        and hitting at the highest point.|                 |
|   +---------------------------------------+   |
|                                                               |
+---------------------------------------------------------------+
|  [Forehand grip]  [21-point scoring]  [Smash tips]            |
|  +-----------------------------------------------+  +------+  |
|  | Type your badminton question...               |  | Send |  |
|  +-----------------------------------------------+  +------+  |
+---------------------------------------------------------------+
```

### 2. Component Architecture (`app/`)

| File | Role | Responsibility |
| :--- | :--- | :--- |
| `app/index.html` | **Structure** | Semantic page layout: header, chat window, prompt chips, and input form |
| `app/style.css` | **Presentation** | Flexbox layout, responsive styling, and chat bubble themes |
| `app/script.js` | **Client Logic** | Captures user input, updates DOM bubbles, and calls Flask `/chat` |

### 3. End-to-End Request Workflow

```mermaid
sequenceDiagram
    actor User
    participant UI as Frontend (index.html / style.css)
    participant JS as Client Logic (script.js)
    participant API as Backend Server (Flask /chat)

    User->>UI: Types question & clicks Send
    UI->>JS: Triggers submit event
    JS->>UI: Appends user message bubble
    JS->>API: POST /chat {"message": "..."}
    Note over API: Retrieval (CSV) + Prompt + Gemini API
    API-->>JS: 200 OK {"reply": "..."}
    JS->>UI: Appends bot response bubble
    UI-->>User: Displays formatted answer
```

### 4. Key User Interactions

1. **Initial Load:** Displays the welcome message bubble and three quick-prompt suggestion chips (`Forehand grip`, `21-point scoring`, `Smash tips`)[cite: 4, 7].
2. **Quick-Prompt Selection:** Clicking any suggestion chip populates or sends the pre-written badminton question immediately[cite: 4, 7].
3. **Custom Question Submission:** Typing a query into the input bar and pressing **Enter** or clicking **Send** appends a right-aligned user bubble and sends a `POST /chat` request to the Flask server[cite: 4, 9, 13].
4. **AI Response Rendering:** Once Flask processes the prompt with the Gemini API (`gemini-2.5-flash-lite`), the response renders inside a left-aligned bot message bubble and auto-scrolls the chat window to the latest message[cite: 4, 9, 13].
    UI-->>User: Displays formatted answer
```
