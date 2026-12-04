"""Tiny local evaluation/tracking job; metrics are illustrative smoke checks."""
from __future__ import annotations

import os
from pathlib import Path

from .rag_pipeline import answer, build_retriever, load_chunks

CASES = [
    ("What is the default retriever?", "retrieval_notes.md"),
    ("What does the evaluation check?", "evaluation_guide.md"),
    ("What does the pipeline return?", "project_overview.md"),
]


def evaluate() -> dict[str, float]:
    retriever = build_retriever(load_chunks())
    reciprocal_ranks = []
    hits = 0
    lengths = []
    for question, expected_source in CASES:
        result = answer(question, top_k=3, retriever=retriever)
        sources = [item["source"] for item in result["sources"]]
        if expected_source in sources:
            rank = sources.index(expected_source) + 1
            reciprocal_ranks.append(1 / rank)
            hits += 1
        else:
            reciprocal_ranks.append(0.0)
        lengths.append(len(result["answer"]))
    return {"hit_at_3": hits / len(CASES), "mrr": sum(reciprocal_ranks) / len(CASES), "avg_answer_chars": sum(lengths) / len(lengths)}


def main() -> None:
    metrics = evaluate()
    try:
        import mlflow
        mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "file:./mlruns"))
        with mlflow.start_run(run_name="local-tfidf-demo"):
            mlflow.log_params({"retriever": os.getenv("RAG_RETRIEVER", "tfidf"), "documents": len(load_chunks()), "cases": len(CASES)})
            mlflow.log_metrics(metrics)
        print(f"MLflow run logged to {os.getenv('MLFLOW_TRACKING_URI', 'file:./mlruns')}")
    except ImportError:
        print("MLflow is not installed; evaluation completed without tracking.")
    print("Illustrative evaluation:", metrics)


if __name__ == "__main__":
    main()
