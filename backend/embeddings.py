
from sentence_transformers import SentenceTransformer


# Load multilingual embedding model
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

model = SentenceTransformer(MODEL_NAME)


# FUNCTION 1: Convert text into embeddings
def generate_embeddings(texts):

    embeddings = model.encode(texts)

    return embeddings


# FUNCTION 2: Convert a single question into embedding
def generate_query_embedding(question):

    embedding = model.encode([question])

    return embedding[0]
