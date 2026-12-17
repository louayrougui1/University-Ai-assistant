# University AI Assistant test33

# University AI Assistant test22

A terminal-based AI study assistant for university students. Each student has their own
document library and conversation history, and the assistant answers questions using
retrieval-augmented generation (RAG) over the student's own academic documents.

## Features

- **Per-student experience** — each student ID gets its own documents, conversations, and chat history.
- **Conversation dashboard** — create new conversations or reopen previous ones; titles are generated automatically from the first message.
- **Persistent history** — students, conversations, and messages are stored in PostgreSQL, so conversations survive restarts.
- **Document-aware answers** — the agent searches the student's indexed documents (PDF, DOCX, TXT, Markdown) through a `search_documents` tool.
- **Transparent sourcing** — answers based on documents say so; when documents don't cover the question, the assistant answers from general knowledge and says the answer is not based on the student's documents.
- **Streaming responses** — answers are streamed to the terminal as they are generated.

## Tech Stack

| Layer                 | Technology                                                                                   |
| --------------------- | -------------------------------------------------------------------------------------------- |
| Language              | Python                                                                                       |
| Agent / orchestration | LangChain (`create_agent`), LangGraph in-memory checkpointer                                 |
| LLM & embeddings      | Google Gemini (`gemini-3.5-flash-lite`, `gemini-embedding-001`) via `langchain-google-genai` |
| Vector store          | ChromaDB (`langchain-chroma`), persisted in `./chroma_db`                                    |
| Relational database   | PostgreSQL via SQLAlchemy                                                                    |
| Document loading      | `PyPDFLoader`, `Docx2txtLoader`, `TextLoader`, recursive character splitting                 |

## Project Structure

```
app/
  main.py                  # Entry point: student selection, dashboard, chat navigation
  agent/
    agent.py               # Builds the student agent, system prompt, checkpointer
  llm/
    model.py               # Gemini chat model
    embeddings.py          # Gemini embeddings
  rag/
    vector_store.py        # Chroma vector store
    retriever.py           # Per-student retriever (filters by student_id, k=10)
    ragChain.py            # Standalone RAG chain
  tools/
    document_tools.py      # search_documents tool over the student's documents
  ingestion/
    loader.py              # Loads supported files from data/students/<student_id>
    splitter.py            # Chunks documents (1000 chars, 200 overlap)
    indexer.py             # Replaces a student's indexed chunks in Chroma
  services/
    student_service.py     # Get or create student + student folder
    conversation_service.py
    message_service.py
    chat_service.py        # Conversation flow, history restore, streaming
    title_service.py       # Auto-generates conversation titles
  database/
    connection.py          # SQLAlchemy engine/session from DATABASE_URL
    init_db.py             # Creates tables
    models/                # Student, Conversation, Message models
    repositories/          # Data access functions
  cli/
    dashboard.py           # Student dashboard menu
    chat.py                # Chat interface
data/
  students/<student_id>/   # Each student's documents
chroma_db/                 # Persisted vector store
tests/
  test_chat_workflow.py    # Manual end-to-end chat workflow script
.env.example
```

## Getting Started

### Prerequisites

- Python 3.11+
- A running PostgreSQL database
- A Google AI Studio API key

### 1. Install dependencies

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install langchain langchain-google-genai langchain-chroma langchain-community langchain-text-splitters chromadb sqlalchemy psycopg2-binary pypdf docx2txt python-dotenv
```

### 2. Configure environment variables

Copy `.env.example` to `.env` and fill in:

```env
GOOGLE_API_KEY="your google api key here, from google ai studio"
DATABASE_URL="your postgres db url here"
```

### 3. Create the database tables

```bash
python -m app.database.init_db
```

This creates the `students`, `conversations`, and `messages` tables.

### 4. Add student documents

Place each student's files in their dedicated folder:

```
data/students/<student_id>/
```

Example: `data/students/student_001/lecture1.pdf`.

- Supported formats: `.pdf`, `.docx`, `.txt`, `.md`
- Subfolders are supported and stored as a `category` metadata field (e.g. `data/students/student_001/exams/...` → category `exams`).

### 5. Index the documents

Documents must be indexed into the vector store before the assistant can search them.
Select the **reindex** option from the main menu.

> **Important:** if you add new files to a student's dedicated folder in `data/students/<student_id>/`,
> you must run the reindex option shown in the menu again so the new material becomes searchable.

### 6. Run the application

```bash
python -m app.main
```

## Usage

1. Enter a student ID (e.g. `student_001`). The student and their folder are created automatically if they don't exist. Type `/exit` to quit.
2. The **Student Dashboard** lists your conversations:
   - `0` — start a new conversation (type your first message; a title is generated automatically)
   - `<number>` — reopen an existing conversation, showing the latest messages
   - `/back` — return to student selection
   - `/exit` — quit
3. Inside a chat, type your message and press Enter. Use `/back` to return to the dashboard or `/exit` to quit.

## Configuration

| Variable         | Description                                                                        |
| ---------------- | ---------------------------------------------------------------------------------- |
| `GOOGLE_API_KEY` | Google AI Studio API key used for the chat model, embeddings, and title generation |
| `DATABASE_URL`   | PostgreSQL connection URL used by SQLAlchemy                                       |

It requires a working `.env`, database tables created, and network access to the Gemini API.
