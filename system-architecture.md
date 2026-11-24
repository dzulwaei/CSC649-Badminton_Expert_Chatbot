### System Architecture

<img width="1560" height="411" alt="FIGMA CSC649@2x" src="https://github.com/user-attachments/assets/55ff63ed-33d1-44f8-9f95-6687f7c2f791">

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
