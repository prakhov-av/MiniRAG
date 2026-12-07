def generate_chunks(text, chunk_len, chunk_overlap):
    chunk_size = chunk_len
    words = text.split()
    start = 0
    chunks = []
    while start < len(words):
        end = start + chunk_size
        chunks.append(" ".join(words[start:end]))
        start = end - chunk_overlap
    return chunks