from essay_agent.database.vector_store import get_vector_store

def retrieve_student_context(query: str):
    vectorstore = get_vector_store()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
    return retriever.invoke(query)
