from lesson_21.rag.ingesrtion.embedder import get_vector
from lesson_21.rag.ingesrtion.repository import get_relevant_chunks
from lesson_21.llm.llm import get_ai_response


def get_response(request):
    request_vector = get_vector(request)
    relevant_chunks = get_relevant_chunks(request_vector, 5)
    for chunk in relevant_chunks:
        print(chunk)
    ai_response = get_ai_response(request, relevant_chunks)
    return ai_response