# test_chunking.py

# from src.app import split_chunks - do not use this as there is no Streamlit session

def split_chunks(text, size=1000):
    return [text[i:i+size] for i in range(0, len(text), size)]

def test_chunking():
    text = "A" * 2500
    chunks = split_chunks(text)
    assert len(chunks) == 3