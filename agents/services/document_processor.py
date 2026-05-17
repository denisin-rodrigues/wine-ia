import os
import PyPDF2
from langchain_text_splitters import RecursiveCharacterTextSplitter

def process_file(file_path):
    """
    Reads a file (PDF or MD) and returns the extracted text.
    """
    ext = os.path.splitext(file_path)[1].lower()
    text = ""

    if ext == '.pdf':
        try:
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF {file_path}: {e}")
    elif ext == '.md' or ext == '.txt':
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception as e:
            print(f"Error reading MD {file_path}: {e}")
    
    return text

def split_text(text, chunk_size=1000, chunk_overlap=200):
    """
    Splits text into chunks using LangChain's RecursiveCharacterTextSplitter.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    return splitter.split_text(text)
