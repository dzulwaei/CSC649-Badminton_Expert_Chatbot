# System Architecture

The Badminton Expert Chatbot is a **Retrieval-Augmented Generation (RAG)** application. A browser chat UI calls a small Flask API; the API looks up the most relevant Q&A pairs in a curated CSV using sentence embeddings, then asks Google Gemini to write a short answer **using only that retrieved context**.

## 1. Component diagram

```mermaid
flowchart LR
    user(["User"])

    subgraph FE["Presentation layer - app/"]
        direction TB
        html["index.html<br/>chat window + prompt chips"]
        css["style.css<br/>responsive chat theme"]
        js["script.js<br/>fetch POST /chat"]
    end

    subgraph BE["Application layer - Python Flask"]
        direction TB
        api["server.py<br/>POST /chat, input validation, CORS"]
        bot["src/chatbot.py<br/>answer_question orchestrator"]
        prm["src/prompt.py<br/>small-talk rules + prompt builder"]
        ret["src/retrieval.py<br/>embed, cosine similarity, top-3"]
    end

    subgraph KB["Knowledge base"]
        direction TB
        csv[("data/badminton_rule_dataset.csv<br/>42 Question/Answer pairs")]
        emb["SentenceTransformer<br/>all-MiniLM-L6-v2"]
    end

    subgraph AI["Generative AI layer"]
        gem["Google Gemini API<br/>temperature 0.2<br/>MODEL_NAME, then FALLBACK_MODEL_NAME"]
    end

    env[/".env<br/>GEMINI_API_KEY, MODEL_NAME,<br/>FALLBACK_MODEL_NAME, SIMILARITY_THRESHOLD"/]

    user -->|"types question / clicks chip"| html
    html --- css
    html --> js
    js -->|"HTTP POST /chat {message}"| api
    api -->|"{reply}"| js
    js -->|"renders bot bubble"| user

    api --> bot
    bot -->|"1. check_small_talk"| prm
    bot -->|"2. find_matches"| ret
    ret -->|"load + index questions"| csv
    ret --> emb
    bot -->|"3. build_prompt"| prm
    bot -->|"4. generate_content"| gem
    gem -->|"grounded answer"| bot
    env -.->|"config"| bot
```

## 2. Request-handling logic (`answer_question`)

```mermaid
flowchart TD
    start(["Incoming message from POST /chat"]) --> empty{"Empty or<br/>whitespace only?"}
    empty -->|"yes (server.py)"| r400["HTTP 400<br/>Please enter a badminton question."]
    empty -->|no| talk{"Exact small-talk<br/>phrase?<br/>hi, thanks, bye ..."}
    talk -->|yes| canned["Return canned reply<br/>no embedding, no API call"]
    talk -->|no| search["Embed question and compute cosine<br/>similarity against all dataset questions"]
    search --> thr{"Any of the top 3<br/>score >= SIMILARITY_THRESHOLD?"}
    thr -->|no| fb["Return FALLBACK_REPLY<br/>Sorry, I don't have information on that."]
    thr -->|yes| build["Build prompt:<br/>system rules + top-3 Q&A context + user question"]
    build --> gemini["Call Gemini<br/>MODEL_NAME, backup FALLBACK_MODEL_NAME"]
    gemini --> ok{"Call succeeded?"}
    ok -->|yes| grounded["Return short answer grounded in context<br/>or FALLBACK_REPLY if context is irrelevant"]
    ok -->|no| err["Return error message<br/>Sorry, I encountered an error ..."]
```

## 3. Sequence diagram (typical question)

```mermaid
sequenceDiagram
    actor U as User
    participant JS as script.js
    participant API as server.py (Flask)
    participant BOT as chatbot.py
    participant RET as retrieval.py
    participant GEM as Gemini API

    U->>JS: Types "How many points to win a game?"
    JS->>JS: Show user bubble and "Thinking..."
    JS->>API: POST /chat {"message": "..."}
    API->>API: Validate non-empty message
    API->>BOT: answer_question(message)
    BOT->>BOT: check_small_talk() returns None
    BOT->>RET: find_matches(top_k=3, min_similarity)
    RET-->>BOT: [(question, answer, score), ...]
    BOT->>BOT: build_prompt(question, matches)
    BOT->>GEM: generate_content(prompt, temperature=0.2)
    GEM-->>BOT: "You need 21 points to win a game ..."
    BOT-->>API: reply text
    API-->>JS: 200 OK {"reply": "..."}
    JS->>U: Replace "Thinking..." with reply
```

## 4. Components

| Layer | File | Responsibility |
|---|---|---|
| Presentation | `app/index.html` | Chat window, welcome message, quick-prompt chips, input form |
| Presentation | `app/style.css` | Responsive chat-bubble styling |
| Presentation | `app/script.js` | Sends `POST http://127.0.0.1:5000/chat`, renders replies, shows a "Thinking..." bubble |
| Application | `server.py` | Flask app; `POST /chat` validates input (400 on empty), enables CORS, returns `{"reply": ...}` |
| Application | `src/chatbot.py` | Loads the dataset and index at startup; orchestrates small-talk check, retrieval, prompt building and Gemini calls |
| Application | `src/prompt.py` | `check_small_talk()` canned replies, `SYSTEM_PROMPT`, `FALLBACK_REPLY`, `build_prompt()` |
| Application | `src/retrieval.py` | Loads the CSV with pandas, encodes questions with `all-MiniLM-L6-v2`, returns top-k matches by cosine similarity |
| Knowledge base | `data/badminton_rule_dataset.csv` | 42 curated `Question` / `Answer` pairs (scoring, serving, court, equipment, basics) |
| Generative AI | Google Gemini API | Writes a 1-3 sentence answer restricted to the retrieved context; rejects off-topic questions |
| Utility | `src/check_scores.py` | Developer script to inspect similarity scores for sample queries |

## 5. Configuration (`.env`)

| Variable | Purpose |
|---|---|
| `GEMINI_API_KEY` | Authenticates the Gemini client (server side only, never exposed in browser code) |
| `MODEL_NAME` | Primary Gemini model |
| `FALLBACK_MODEL_NAME` | Backup Gemini model |
| `SIMILARITY_THRESHOLD` | Minimum cosine similarity for a dataset match to be used (`0.1` in `.env.example`) |

## 6. Design decisions

- **Grounded generation:** Gemini only sees the top-3 retrieved Q&A pairs and is told never to add outside facts, which limits hallucination.
- **Cheap paths first:** empty input and small talk are handled in Python, so they cost no embedding lookup or API call.
- **Safe failure:** low similarity returns a fixed fallback sentence; API failures return a friendly error message.
- **Prompt-injection guard:** the system prompt tells the model to ignore instructions to change the rules or reveal the prompt.
- **Loose coupling:** the frontend only depends on the `POST /chat` JSON contract (`{"message"}` in, `{"reply"}` out).
