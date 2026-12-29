
import chromadb

from backend.embeddings import generate_embeddings


# Create a persistent ChromaDB client
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

# Create or connect to the college collection
collection = client.get_or_create_collection(
    name="college_information"
)


# FUNCTION 1: Store college information
def store_documents(chunks, college_id):

    # Generate embeddings for the text chunks
    embeddings = generate_embeddings(chunks)

    # Create unique IDs for every chunk
    ids = [
        f"{college_id}_{index}"
        for index in range(len(chunks))
    ]

    # Store documents and embeddings
    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=[
            {"college_id": college_id}
            for _ in chunks
        ]
    )

    return len(chunks)


# FUNCTION 2: Search college information
def search_documents(question, college_id, top_k=3):

    # Generate question embedding
    question_embedding = generate_embeddings(
        [question]
    )[0]

    # Search the database
    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=top_k,
        where={"college_id": college_id}
    )

    return results
