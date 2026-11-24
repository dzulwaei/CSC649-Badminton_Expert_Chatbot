# CSC649-Badminton_Expert_Chatbot

## 🎨 Frontend Blueprint & Workflow

The frontend is built with **HTML5**, **CSS3**, and **JavaScript** inside `app/`, communicating with the Python backend via a JSON REST API.

### 1. UI Layout Wireframe
```text
+-------------------------------------------------------------------+
|  [HEADER]  🏸 Badminton Expert Chatbot (CSC649)                   |
+-------------------------------------------------------------------+
|                                                                   |
|  [CHAT DISPLAY AREA - Scrollable Window]                          |
|                                                                   |
|   +-----------------------------------------+                     |
|   | [Bot]: Hello! Ask me anything about     |                     |
|   |        badminton rules, grip, or tips.  |                     |
|   +-----------------------------------------+                     |
|                                                                   |
|                     +-----------------------------------------+   |
|                     | [User]: How do I improve my smash?      |   |
|                     +-----------------------------------------+   |
|                                                                   |
|   +-----------------------------------------+                     |
|   | [Bot]: Focus on pronating your forearm  |                     |
|   |        and hitting at the highest point.|                     |
|   +-----------------------------------------+                     |
|                                                                   |
+-------------------------------------------------------------------+
|  [INPUT AREA]  [ Type your badminton question here...  ] [ Send ] |
+-------------------------------------------------------------------+

### 2. Component Architecture (`app/`)
| File | Role | Responsibility |
| :--- | :--- | :--- |
| `app/index.html` | **Structure** | Semantic page layout: header, scrollable chat history container, input field, and send button. |
| `app/style.css` | **Presentation** | Flexbox layout, responsive sizing, and distinct chat bubble styling for user vs. bot messages. |
| `app/script.js` | **Client Logic** | Captures user input, updates the chat DOM, and sends async `POST` requests to `/chat`. |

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