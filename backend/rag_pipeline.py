
from backend.vector_store import search_documents


# FUNCTION 1: Retrieve relevant college information
def retrieve_context(question, college_id, top_k=3):

    results = search_documents(
        question,
        college_id,
        top_k
    )

    documents = results.get("documents", [[]])[0]

    # Remove empty results
    relevant_documents = [
        document
        for document in documents
        if document.strip()
    ]

    return relevant_documents


# FUNCTION 2: Prepare information for the AI
def prepare_prompt(question, college_id):

    context = retrieve_context(
        question,
        college_id
    )

    if not context:
        return None

    context_text = "\n\n".join(context)

    prompt = f"""
You are a helpful college information assistant.

Answer the user's question using ONLY the
college information provided below.

If the answer is not available, say:
"Sorry, I couldn't find this information
in the college website."

COLLEGE INFORMATION:
{context_text}

USER QUESTION:
{question}

ANSWER:
"""

    return prompt
