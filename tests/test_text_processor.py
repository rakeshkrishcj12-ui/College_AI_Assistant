
from backend.text_processor import clean_text, split_text


# TEST 1: Text cleaning
def test_clean_text():

    original_text = """
    ABC Engineering College


    Welcome    to our college.

       Admissions   Open
    """

    result = clean_text(original_text)

    assert result == (
        "ABC Engineering College "
        "Welcome to our college. "
        "Admissions Open"
    )


# TEST 2: Check split_text returns a list
def test_split_text_returns_list():

    text = "A" * 250

    result = split_text(text)

    assert isinstance(result, list)


# TEST 3: Check multiple chunks are created
def test_split_text_multiple_chunks():

    text = "A" * 250

    result = split_text(text)

    assert len(result) > 1


# TEST 4: Check chunk size
def test_split_text_chunk_size():

    text = "A" * 250

    result = split_text(text)

    for chunk in result:
        assert len(chunk) <= 100


# TEST 5: Check overlap between chunks
def test_split_text_overlap():

    text = "A" * 250

    result = split_text(text)

    assert result[0][-20:] == result[1][:20]


# TEST 6: Check invalid chunk size
def test_invalid_chunk_size():

    text = "College information"

    try:
        split_text(text, chunk_size=0)

    except ValueError:
        assert True

    else:
        assert False


# TEST 7: Check invalid overlap
def test_invalid_overlap():

    text = "College information"

    try:
        split_text(text, chunk_size=100, overlap=100)

    except ValueError:
        assert True

    else:
        assert False
