from pathlib import Path

from src.rag_pipeline import TfidfRetriever, answer, load_chunks


ROOT = Path(__file__).parents[1]


def test_load_and_search():
    chunks = load_chunks(ROOT / "data" / "documents")
    retriever = TfidfRetriever(chunks)
    results = retriever.search("What is the default retriever?", top_k=2)
    assert len(results) == 2
    assert results[0]["chunk"].source == "retrieval_notes.md"
    assert results[0]["score"] > 0


def test_extractive_answer_has_sources():
    chunks = load_chunks(ROOT / "data" / "documents")
    result = answer("What does the evaluation check?", top_k=2, retriever=TfidfRetriever(chunks))
    assert result["mode"] == "extractive"
    assert any(source["source"] == "evaluation_guide.md" for source in result["sources"])


def test_empty_question_rejected():
    try:
        answer("   ")
    except ValueError as exc:
        assert "empty" in str(exc)
    else:
        raise AssertionError("empty question should fail")
