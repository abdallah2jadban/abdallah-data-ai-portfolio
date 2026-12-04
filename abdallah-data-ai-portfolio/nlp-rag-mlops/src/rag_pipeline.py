"""Small dependency-light RAG pipeline with lazy optional adapters."""
from __future__ import annotations

import importlib
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass(frozen=True)
class Chunk:
    text: str
    source: str
    chunk_id: int


def _env_int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, str(default)))
    except ValueError:
        return default


def load_chunks(directory: str | Path | None = None) -> list[Chunk]:
    """Load Markdown files and split them deterministically into overlapping chunks."""
    root = Path(directory or os.getenv("RAG_DOCUMENTS_DIR", "data/documents"))
    if not root.is_absolute():
        root = Path.cwd() / root
    if not root.exists():
        raise FileNotFoundError(f"Document directory does not exist: {root}")
    size = max(100, _env_int("RAG_CHUNK_SIZE", 900))
    overlap = max(0, min(size - 1, _env_int("RAG_CHUNK_OVERLAP", 120)))
    if os.getenv("RAG_USE_LANGCHAIN", "0").lower() in {"1", "true", "yes"}:
        try:
            from langchain_community.document_loaders import TextLoader
            from langchain_text_splitters import RecursiveCharacterTextSplitter
        except ImportError as exc:
            raise RuntimeError("RAG_USE_LANGCHAIN=1 requires langchain-community and langchain-text-splitters") from exc
        splitter = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=overlap)
        langchain_chunks: list[Chunk] = []
        for path in sorted(root.glob("*.md")):
            docs = splitter.split_documents(TextLoader(str(path), encoding="utf-8").load())
            langchain_chunks.extend(Chunk(doc.page_content.strip(), path.name, index) for index, doc in enumerate(docs) if doc.page_content.strip())
        if langchain_chunks:
            return langchain_chunks
    chunks: list[Chunk] = []
    for path in sorted(root.glob("*.md")):
        text = path.read_text(encoding="utf-8").strip()
        start, chunk_id = 0, 0
        while start < len(text):
            piece = text[start : start + size].strip()
            if piece:
                chunks.append(Chunk(piece, path.name, chunk_id))
                chunk_id += 1
            if start + size >= len(text):
                break
            start += size - overlap
    if not chunks:
        raise ValueError(f"No Markdown documents found in {root}")
    return chunks


class TfidfRetriever:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform([c.text for c in chunks])

    def search(self, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix).ravel()
        order = scores.argsort()[::-1][: max(1, top_k)]
        return [{"chunk": self.chunks[i], "score": float(scores[i])} for i in order]


class FaissRetriever:
    """Optional dense adapter; requires sentence-transformers and faiss-cpu."""
    def __init__(self, chunks: list[Chunk]):
        try:
            faiss = importlib.import_module("faiss")
            SentenceTransformer = importlib.import_module("sentence_transformers").SentenceTransformer
        except ImportError as exc:
            raise RuntimeError("FAISS adapter requires faiss-cpu and sentence-transformers") from exc
        self.chunks = chunks
        self.model = SentenceTransformer(os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"))
        embeddings = self.model.encode([c.text for c in chunks], normalize_embeddings=True)
        self.index = faiss.IndexFlatIP(embeddings.shape[1])
        self.index.add(embeddings)

    def search(self, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        vector = self.model.encode([query], normalize_embeddings=True)
        scores, indices = self.index.search(vector, max(1, top_k))
        return [{"chunk": self.chunks[int(i)], "score": float(s)} for s, i in zip(scores[0], indices[0]) if i >= 0]


class ChromaRetriever:
    """Optional local persistent dense adapter; requires chromadb and sentence-transformers."""
    def __init__(self, chunks: list[Chunk]):
        try:
            chromadb = importlib.import_module("chromadb")
            SentenceTransformer = importlib.import_module("sentence_transformers").SentenceTransformer
        except ImportError as exc:
            raise RuntimeError("Chroma adapter requires chromadb and sentence-transformers") from exc
        self.chunks = chunks
        self.model = SentenceTransformer(os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"))
        client = chromadb.PersistentClient(path=os.getenv("CHROMA_DIR", ".chroma"))
        self.collection = client.get_or_create_collection("rag_documents")
        ids = [f"{c.source}:{c.chunk_id}" for c in chunks]
        self.collection.upsert(ids=ids, documents=[c.text for c in chunks], embeddings=self.model.encode([c.text for c in chunks]).tolist(), metadatas=[{"source": c.source, "chunk_id": c.chunk_id} for c in chunks])

    def search(self, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        result = self.collection.query(query_embeddings=self.model.encode([query]).tolist(), n_results=max(1, top_k), include=["documents", "distances", "metadatas"])
        return [{"chunk": Chunk(text, meta["source"], int(meta["chunk_id"])), "score": 1.0 - float(distance)} for text, distance, meta in zip(result["documents"][0], result["distances"][0], result["metadatas"][0])]


def build_retriever(chunks: list[Chunk] | None = None):
    chunks = chunks or load_chunks()
    kind = os.getenv("RAG_RETRIEVER", "tfidf").lower()
    if kind == "faiss":
        return FaissRetriever(chunks)
    if kind == "chroma":
        return ChromaRetriever(chunks)
    if kind != "tfidf":
        raise ValueError("RAG_RETRIEVER must be tfidf, faiss, or chroma")
    return TfidfRetriever(chunks)


def _extractive_answer(question: str, results: list[dict[str, Any]]) -> str:
    question_terms = set(re.findall(r"[a-zA-ZÀ-ÿ0-9]{3,}", question.lower()))
    sentences: list[tuple[float, str]] = []
    for result in results:
        for sentence in re.split(r"(?<=[.!?])\s+", result["chunk"].text.replace("\n", " ")):
            terms = set(re.findall(r"[a-zA-ZÀ-ÿ0-9]{3,}", sentence.lower()))
            overlap = len(question_terms & terms) / max(1, len(question_terms))
            sentences.append((overlap + result["score"] * 0.1, sentence.strip()))
    selected = [s for _, s in sorted(sentences, reverse=True) if s]
    return " ".join(dict.fromkeys(selected[:2])) or "No relevant evidence was found in the local corpus."


def answer(question: str, top_k: int | None = None, retriever=None) -> dict[str, Any]:
    if not question or not question.strip():
        raise ValueError("question must not be empty")
    top_k = top_k or _env_int("RAG_TOP_K", 3)
    retriever = retriever or build_retriever()
    results = retriever.search(question.strip(), top_k)
    mode = "extractive"
    final_answer = _extractive_answer(question, results)
    if os.getenv("RAG_GENERATOR", "extractive").lower() == "hf_local":
        try:
            from transformers import pipeline
            generator = pipeline("text-generation", model=os.getenv("HF_MODEL_NAME", "sshleifer/tiny-gpt2"), local_files_only=True)
            prompt = f"Context: {' '.join(r['chunk'].text for r in results)}\nQuestion: {question}\nAnswer:"
            final_answer = generator(prompt, max_new_tokens=80, do_sample=False)[0]["generated_text"].split("Answer:", 1)[-1].strip()
            mode = "hf_local"
        except Exception:
            pass
    return {"question": question, "answer": final_answer, "mode": mode, "sources": [{"source": r["chunk"].source, "chunk_id": r["chunk"].chunk_id, "score": round(r["score"], 6), "excerpt": r["chunk"].text[:400]} for r in results]}


# Public aliases useful in notebooks and portfolio demos.
index = load_chunks
search = lambda query, top_k=3: build_retriever().search(query, top_k)
