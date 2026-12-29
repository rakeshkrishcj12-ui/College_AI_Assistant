
from backend.vector_store import (
    store_documents,
    search_documents,
    collection
)


def test_store_documents():

    chunks = [
        "ABC College offers Mechanical Engineering.",
        "The admission fee is Rs. 50000.",
        "The college is located in Chennai."
    ]

    college_id = "test_college_1"

    result = store_documents(chunks, college_id)

    assert result == 3


def test_search_documents():

    question = "What is the admission fee?"

    results = search_documents(
        question,
        "test_college_1",
        top_k=2
    )

    documents = results["documents"][0]

    assert len(documents) == 2

    assert any(
        "50000" in document
        for document in documents
    )


def test_college_data_separation():

    results = search_documents(
        "What courses are available?",
        "another_college",
        top_k=3
    )

    assert len(results["documents"][0]) == 0
