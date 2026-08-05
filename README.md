# Job Intel

An AI-powered job application assistant. Paste a job posting and your resume — it extracts the job's requirements into structured data, compares them against your actual experience using semantic search (RAG), and generates a tailored cover letter grounded only in what your resume really says.

Built because I'm the user: I'm actively job hunting, so every feature gets tested against real postings and a real resume.

## How it works

1. **Analyze** — an LLM extracts a job posting's required skills, nice-to-haves, experience level, and responsibilities into validated JSON
2. **Match** — your resume is chunked by section, embedded, and stored in a vector database; each job requirement retrieves the most relevant resume chunks via semantic search, producing a match score and gap analysis
3. **Generate** — a cover letter is written using *only* the retrieved resume chunks, so it never invents experience you don't have

Grounding generation in retrieved content is the core RAG pattern this project demonstrates: retrieval constrains generation, eliminating hallucinated claims.

## Tech stack

- **FastAPI + Uvicorn** — API framework and server
- **Pydantic** — request/response validation and auto-generated API docs
- **OpenAI API** — requirement extraction, embeddings, and generation
- **Chroma** — local vector database for semantic search
- **PostgreSQL** (planned) — application history
- **React** (planned) — frontend

## Project structure

```
app/
├── main.py            # app entry point, router wiring
├── api/
│   ├── routes.py      # endpoints
│   └── schemas.py     # Pydantic request/response models
├── core/
│   ├── config.py      # settings, loads API keys from .env
│   ├── prompts.py     # LLM prompt templates
│   └── rag.py         # ties retrieval + generation together
├── services/          # business logic: llm, chunking, embeddings, retrieval
└── storage/           # vector store (Chroma) and metadata store
```

Request flow: `routes.py` receives → `schemas.py` validates → `services/` thinks → `storage/` persists → response.

## Getting started

```bash
git clone <repo-url>
cd job-intel
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env       # then add your OPENAI_API_KEY
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API docs.

## API

| Endpoint | Method | Description | Status |
|----------|--------|-------------|--------|
| `/health` | GET | Liveness check | ✅ |
| `/job/analyze` | POST | Extract structured requirements from a job posting | 🚧 In progress |
| `/resume` | POST | Ingest and index a resume | Planned |
| `/match` | POST | Match score + gap analysis against an analyzed job | Planned |
| `/cover-letter` | POST | Grounded cover letter generation | Planned |

## Roadmap

- [x] **Phase 0 — Skeleton**: FastAPI app running with health check and docs
- [ ] **Phase 1 — Job Posting Analyzer**: LLM extraction of structured requirements *(current)*
- [ ] **Phase 2 — RAG Core**: resume chunking, embeddings, Chroma indexing, semantic matching with gap analysis
- [ ] **Phase 3 — Generation & Polish**: grounded cover letters, PostgreSQL history, React frontend, deployment
