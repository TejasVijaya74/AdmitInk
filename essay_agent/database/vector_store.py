from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from config import settings

def get_vector_store():
    return Chroma(
        persist_directory=settings.CHROMA_PERSIST_DIR,
        embedding_function=OpenAIEmbeddings(),
        collection_name="student_history"
    )
