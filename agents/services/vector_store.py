import os
from django.conf import settings
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

def create_or_update_vector_store(course, text_chunks):
    """
    Takes a list of text chunks, embeds them using OpenAI, 
    and saves the FAISS index locally based on the course ID.
    """
    if not text_chunks:
        return None

    # We assume OPENAI_API_KEY is in settings or environment
    embeddings = OpenAIEmbeddings()
    
    documents = [Document(page_content=chunk, metadata={"course_id": str(course.id)}) for chunk in text_chunks]

    vector_store = FAISS.from_documents(documents, embeddings)
    
    # Ensure a directory exists for vector stores
    index_dir = os.path.join(settings.BASE_DIR, 'vector_stores', str(course.school.id))
    os.makedirs(index_dir, exist_ok=True)
    
    index_path = os.path.join(index_dir, str(course.id))
    vector_store.save_local(index_path)
    
    return index_path

def get_vector_store(index_path):
    """
    Loads an existing FAISS index.
    """
    embeddings = OpenAIEmbeddings()
    try:
        return FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)
    except Exception as e:
        print(f"Error loading FAISS index from {index_path}: {e}")
        return None
