
from backend.gemini_client import generate_answer

def test_gemini_response():

    prompt = "Reply with exactly: Gemini connection successful"

    answer = generate_answer(prompt)

    assert answer is not None
    assert len(answer.strip()) > 0

    print("Gemini response:", answer)