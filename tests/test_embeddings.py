
from backend.embeddings import (
    generate_embeddings,
    generate_query_embedding
)


def test_generate_embeddings():

    texts = [
        "What are the admission fees?",
        "What courses does the college offer?"
    ]

    result = generate_embeddings(texts)

    assert result.shape[0] == 2

    assert result.shape[1] == 384


def test_generate_query_embedding():

    question = "What is the admission fee?"

    result = generate_query_embedding(question)

    assert len(result) == 384

