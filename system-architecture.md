### System Architecture
<img width="1869" height="409" alt="FIGMA CSC649@2x (1)" src="https://github.com/user-attachments/assets/dc19dd71-006b-4bca-9f98-b407aa6746b6" />

This project follows a **three-tier Retrieval-Augmented Generation (RAG) architecture** that separates the user interface, server-side knowledge retrieval, and AI inference:

1. **Frontend Layer (`app/`)**
   - **`index.html`:** Renders the chat interface and clickable quick-prompt chips.
   - **`style.css`:** Applies the responsive bubble-style chat theme.
   - **`script.js`:** Manages DOM updates and sends asynchronous `POST /chat` requests via the Fetch API.

2. **Backend Layer (`Flask`)**
   - **`POST /chat` Endpoint:** Receives incoming user messages from the frontend.
   - **`CSV Knowledge Retrieval`:** Searches the local badminton CSV dataset for relevant domain context.
   - **`Prompt Builder`:** Combines the user's question with the retrieved CSV records into a structured prompt.

3. **AI Engine**
   - **`Gemini API (gemini-3.5-flash-lite)`:** Processes the enriched prompt and returns a grounded response as a `200 OK` JSON reply back to the frontend.
