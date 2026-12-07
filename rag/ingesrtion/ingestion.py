from lesson_21.rag.ingesrtion.loader import get_content
from lesson_21.rag.ingesrtion.cleaner import clean_content
from lesson_21.rag.ingesrtion.chunker import generate_chunks
from lesson_21.rag.ingesrtion.embedder import get_vectors
from lesson_21.rag.ingesrtion.repository import save

content = get_content()
cleaned_content = clean_content(content)
chunks = generate_chunks(cleaned_content, 100, 10)
embedded_chunks = get_vectors(chunks)
save(embedded_chunks)
