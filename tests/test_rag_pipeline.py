
from backend.rag_pipeline import (
    retrieve_context,
    prepare_prompt
)


def test_retrieve_context():

    results = retrieve_context(
        "What is the admission fee?",
        "test_college_1"
    )

    assert len(results) > 0

    assert any(
        "50000" in document
        for document in results
    )


def test_prepare_prompt():

    prompt = prepare_prompt(
        "What is the admission fee?",
        "test_college_1"
    )

    assert prompt is not None

    assert "50000" in prompt

    assert "USER QUESTION" in prompt


def test_unknown_college():

    prompt = prepare_prompt(
        "What is the admission fee?",
        "unknown_college"
    )

    assert prompt is None
