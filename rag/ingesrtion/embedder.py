from sentence_transformers import SentenceTransformer


model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')


def get_vector(content):
    return model.encode(content)


def get_vectors(chunks):
    result = []
    for chunk in chunks:
        vector = get_vector(chunk)
        result.append([chunk, vector])
    return result