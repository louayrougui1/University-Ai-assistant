# AGENTS.md

## Project Overview
University AI Assistant is a terminal-based, per-student study assistant built with LangChain/LangGraph, Google Gemini, ChromaDB, and PostgreSQL. Students chat with an agent that retrieves answers from their own academic documents (PDF, DOCX, TXT, MD) and keeps persistent conversation history.

## Tech Stack
- Python 3.11+
- LangChain `create_agent` + LangGraph `InMemorySaver` checkpointer
- Google Gemini chat (`gemini-3.5-flash-lite`) and embeddings (`gemini-embedding-001`) via `langchain-google-genai`
- ChromaDB vector store persisted at `./chroma_db`
- PostgreSQL via SQLAlchemy (declarative models + repository layer)
- Document loaders: `PyPDFLoader`, `Docx2txtLoader`, `TextLoader`; splitter: `RecursiveCharacterTextSplitter` (1000 chars, 200 overlap)

## Commands
```bash
# Install dependencies
pip install -r requirements.txt

# Create database tables
python -m app.database.init_db

# Run the app
python -m app.main

# Syntax check
python -m py_compile app/main.py
```
There is no automated pytest suite. `tests/test_chat_workflow.py` is a manual end-to-end script that hits the real DB and Gemini API.

## Environment
Requires a `.env` file (loaded via `python-dotenv`) with:
- `GOOGLE_API_KEY` — Google AI Studio key for chat, embeddings, title generation
- `DATABASE_URL` — PostgreSQL connection URL

If `DATABASE_URL` is missing or the DB is unreachable, `app/database/connection.py` prints a styled error and exits with code 1 at import time.

## Entry Flow
`app/main.py`:
1. Enter student ID (`/exit` quits).
2. `student_service.get_or_create_student` creates the DB row and folder `data/students/<student_id>/` if needed.
3. Build a student-scoped agent (`get_student_agent`) with the `search_documents` tool.
4. Dashboard: `0` starts a new conversation, a number opens one, `/index` re-indexes documents, `/back` returns to student selection.
5. Chat loop supports `/back` and `/exit`.

## Architecture / Data Flow
- **Agent** (`app/agent/agent.py`): `create_agent` with `chat_model`, per-student `search_documents` tool, system prompt telling it to search documents first and clearly distinguish document-based vs general-knowledge answers. Uses a fresh `InMemorySaver` per agent instance.
- **Chat service** (`app/services/chat_service.py`): generates a title, saves user/assistant messages to PostgreSQL, streams the agent response (`stream_mode="messages"`), and restores prior messages from PostgreSQL into the checkpointer when a conversation is reopened with an empty in-memory state.
- **RAG**: `retriever.py` filters Chroma by `student_id` metadata, `k=10`, similarity search. `tools/document_tools.py` wraps the retriever in the `search_documents` tool. `rag/ragChain.py` contains a standalone RAG chain (currently has a duplicated/broken definition — not used by the main app; fix if you touch it).
- **Ingestion**: `loader.py` recursively loads supported files from `data/students/<student_id>/`, tagging metadata `student_id`, relative `source`, and `category` (first subfolder name or `general`). `splitter.py` chunks them. `indexer.py` deletes the student's previous chunks from Chroma, adds new chunks in batches of 15 (with a 10s sleep between batches), prints progress, and returns the indexed chunk count. `main.py` calls it on `/index`.
- **Titles** (`app/services/title_service.py`): asks Gemini for a short title (max 5 words) from the first message.
- **Persistence**:
  - `students` (id, created_at)
  - `conversations` (uuid id, student_id FK cascade, title, created_at, updated_at; updated when messages are added; dashboard lists ordered by `updated_at` desc)
  - `messages` (uuid id, conversation_id FK cascade, role `user`/`assistant` check constraint, content, created_at)
- **Layer conventions**: `database/models` = ORM models, `database/repositories` = SQLAlchemy session queries, `services` = business logic and ownership checks (e.g., a student can only access their own conversations/messages), `cli` = terminal presentation.

## CLI & Styling Conventions
All terminal output goes through `app/cli/theme.py`:
- Use `style(text, *SOME_STYLE)` — never raw ANSI codes or unstyled user-facing `print`.
- Semantic styles:
  - `ERROR_STYLE` — all error messages (including `try/except` failures)
  - `INFO_STYLE` — informational/status messages
  - `HINT_STYLE` — hints and secondary/help text
  - `ACCENT_STYLE` — prompts and progress text
  - `SUCCESS_STYLE` — success messages
  - `USER_STYLE` / `ASSISTANT_STYLE` — chat labels
  - `OPTION_STYLE` — menu options
  - `TITLE_STYLE` / `header(...)` — headers
- Colors auto-disable when `NO_COLOR` is set or stdout is not a TTY (`theme.py` handles Windows console setup).
- Use `prompt(text, *STYLE)` for styled `input()` prompts.
- Errors should be printed with `ERROR_STYLE`; preserve `\n` prefix when output follows a `\r` progress line so it doesn't overwrite it.

## Important Notes for Changes
- Keep ownership checks when adding queries: conversations/messages are scoped by `student_id`.
- Adding new files to `data/students/<student_id>/` requires re-indexing via `/index` in the app.
- Do not commit `.env`, API keys, `chroma_db/`, or generated `__pycache__/` artifacts.
- If you change CLI output, follow the styling rules above and update `theme.py` only if a new semantic style is genuinely needed.
- Minor known cleanup: duplicated imports/definitions in `app/database/repositories/message_repository.py` and `app/rag/ragChain.py`; `app/memory/` and `app/config/` are currently empty placeholders.
