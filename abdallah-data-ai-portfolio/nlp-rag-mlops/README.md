# NLP RAG MLOps — portfolio project

A small, reproducible Retrieval-Augmented Generation (RAG) reference project showcasing **Hugging Face, LangChain, FAISS, ChromaDB, RAG, MLflow, FastAPI, Docker and GitHub Actions** without requiring an API key, private data or network access at runtime.

> The bundled Markdown documents are explicitly synthetic/illustrative demonstrations. They are not scientific evidence, production benchmarks, or domain advice.

## What is included

- A zero-credential baseline: local Markdown corpus + scikit-learn TF-IDF retriever + extractive answer fallback.
- A FastAPI service with `GET /health` and `POST /query`.
- A local MLflow tracking script (`src/train.py`) that logs corpus and retrieval metrics when MLflow is installed.
- Optional adapters for LangChain document loading, FAISS vector search, ChromaDB persistence, and a local Hugging Face text-generation model.
- Docker and GitHub Actions examples suitable for a portfolio repository.

## Quickstart (offline after base installation)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python -m src.train
uvicorn src.api:app --host 0.0.0.0 --port 8000
```

Then:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/query \
  -H 'content-type: application/json' \
  -d '{"question":"What does the evaluation document recommend?","top_k":2}'
```

The baseline never downloads a model. If `mlflow` is unavailable, `train.py` still runs its evaluation and reports that tracking was skipped.

## Configuration

Copy `.env.example` to `.env` and export variables as needed. The application reads environment variables directly; loading `.env` is intentionally not required.

| Variable | Default | Purpose |
|---|---:|---|
| `RAG_DOCUMENTS_DIR` | `data/documents` | Markdown corpus path |
| `RAG_TOP_K` | `3` | Default number of retrieved chunks |
| `RAG_CHUNK_SIZE` | `900` | Approximate characters per chunk |
| `RAG_CHUNK_OVERLAP` | `120` | Character overlap between chunks |
| `RAG_RETRIEVER` | `tfidf` | `tfidf`, `faiss`, or `chroma` (optional adapters) |
| `RAG_GENERATOR` | `extractive` | `extractive` or `hf_local` |
| `HF_MODEL_NAME` | `sshleifer/tiny-gpt2` | Local Hugging Face model identifier/path; must already be cached for offline use |
| `CHROMA_DIR` | `.chroma` | Chroma persistence directory |
| `MLFLOW_TRACKING_URI` | `file:./mlruns` | Local MLflow tracking URI |

## Optional extensions, exactly

Install only the integrations you want:

```bash
pip install -r requirements-optional.txt
```

- **LangChain**: `langchain-community` provides `TextLoader` and `RecursiveCharacterTextSplitter`. The adapter is selected by `RAG_USE_LANGCHAIN=1`; otherwise the built-in deterministic loader/chunker is used.
- **FAISS**: `faiss-cpu` plus `sentence-transformers` enables `FaissRetriever`. Set `RAG_RETRIEVER=faiss`. Embeddings are produced locally with `sentence-transformers`; the model must be present in the local cache or supplied as a local path through `EMBEDDING_MODEL`.
- **ChromaDB**: `chromadb` plus `sentence-transformers` enables `ChromaRetriever`. Set `RAG_RETRIEVER=chroma`; vectors are persisted under `CHROMA_DIR`. No hosted Chroma service is used.
- **Hugging Face**: `transformers` plus `torch` enables `LocalHuggingFaceGenerator`. Set `RAG_GENERATOR=hf_local` and point `HF_MODEL_NAME` to a local/cached causal language model. No token or hosted inference endpoint is used. The baseline automatically falls back to extractive answers if the packages/model are unavailable.

Optional integrations are deliberately lazy-imported. Selecting an unavailable adapter raises a clear configuration error rather than making the baseline fail at import time.

## API contract

`POST /query` accepts:

```json
{"question":"What is this project?","top_k":3}
```

and returns `question`, `answer`, `mode`, and retrieved `sources` with filename, score and excerpt. Empty questions are rejected with HTTP 422.

## MLOps notes

`python -m src.train` evaluates a small set of illustrative questions using hit@k, mean reciprocal rank, and average answer length. It logs parameters and metrics to local MLflow when available. These numbers are demo health checks, not scientific results.

## Docker

```bash
docker compose up --build
```

The image runs Uvicorn on port 8000 and mounts `mlruns` for local experiment artifacts. The service is intentionally stateless aside from optional Chroma persistence.

## Quality and limitations

The corpus is tiny and synthetic. TF-IDF is a transparent baseline, not a semantic retriever. Extractive answers quote relevant sentences and should not be mistaken for grounded generative reasoning. For production, add authenticated access, observability, evaluation datasets, prompt-injection defenses, a stronger embedding model, and data governance.

## License

Use this educational example under the license chosen by the repository owner. The bundled demonstration text is original synthetic content.
