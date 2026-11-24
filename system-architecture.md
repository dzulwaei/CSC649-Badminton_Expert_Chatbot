### System Architecture
<img width="1869" height="409" alt="FIGMA CSC649@2x (1)" src="https://github.com/user-attachments/assets/dc19dd71-006b-4bca-9f98-b407aa6746b6" />

This project follows a **three-tier Retrieval-Augmented Generation (RAG) architecture** featuring semantic search, CSV-first query routing, and domain-restricted AI fallback:

1. **Frontend Layer (`app/`)**
   - **`index.html`:** Renders the chat interface, initial welcome message, and quick-prompt chips.
   - **`style.css`:** Applies the responsive bubble-style chat theme.
   - **`script.js`:** Manages DOM updates and sends asynchronous `POST /chat` requests via the Fetch API.

2. **Backend Layer (`Python Flask`)**
   - **`POST /chat` Endpoint:** Receives incoming user queries from the frontend.
   - **`retrieval.py` (Semantic Search & Fallback Routing):** Uses `sentence-transformer` embeddings to match queries against the 30-item CSV knowledge base (including greetings and farewells). If a match is found, it returns a `Direct Match (200 OK)` response immediately; otherwise, it routes the query to the AI fallback path.
   - **`Prompt Builder`:** Applies a mandatory system prompt with domain restrictions so the chatbot only answers badminton-related inquiries and rejects off-topic questions.

3. **AI Engine (`Gemini API`)**
   - **`Dynamic Model Switching`:** Uses a secured API key and switches models based on traffic and availability to return a `200 OK JSON Reply` back to the frontend.
