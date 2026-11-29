
### System Architecture
<img width="1856" height="576" alt="Gemini_Generated_Image_xrliccxrliccxrli" src="https://github.com/user-attachments/assets/aac88c0c-2aae-4c99-acd2-b5d27fe5ee1f" />

This project follows a **three-tier Retrieval-Augmented Generation (RAG) architecture** featuring semantic search, CSV-first query routing, and domain-restricted AI fallback: (Correction: +1000 Q&A)

1. **Frontend Layer (`app/`)**
   - **`index.html`:** Renders the chat interface, initial welcome message, and quick-prompt chips.
   - **`style.css`:** Applies the responsive bubble-style chat theme.
   - **`script.js`:** Manages DOM updates and sends asynchronous `POST /chat` requests via the Fetch API.

2. **Backend Layer (`Python Flask`)**
   - **`POST /chat` Endpoint:** Receives incoming user queries from the frontend.
   - **`retrieval.py` (Semantic Search & Fallback Routing):** Uses `sentence-transformer` embeddings to match queries against the 30-item CSV knowledge base (including greetings and farewells). If a match is found, it returns a `Direct Match (200 OK)` response immediately; otherwise, it routes the query to the AI fallback path.
   - **`Prompt Builder`:** Applies a mandatory system prompt with domain restrictions so the chatbot only answers badminton-related inquiries and rejects off-topic questions.

3. **AI Engine (`Gemini API`)**
   - **`Dynamic Model Switching`:** Receives the restricted prompt from the backend and uses a secured API key to switch models based on traffic and availability to generate the AI response.
