from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from agents.services.vector_store import get_vector_store

# Define State
class GraphState(TypedDict):
    question: str
    chat_history: List[dict]
    context: str
    answer: str
    system_prompt: str
    faiss_index_path: str
    total_tokens: int

def retrieve(state: GraphState):
    """
    Retrieve documents from FAISS
    """
    question = state["question"]
    faiss_index_path = state["faiss_index_path"]
    
    if faiss_index_path:
        vector_store = get_vector_store(faiss_index_path)
        if vector_store:
            retriever = vector_store.as_retriever(search_kwargs={"k": 3})
            docs = retriever.invoke(question)
            context = "\n\n".join([doc.page_content for doc in docs])
            return {"context": context}
    
    return {"context": "Nenhum contexto encontrado."}

def generate(state: GraphState):
    """
    Generate answer using ChatOpenAI
    """
    question = state["question"]
    context = state["context"]
    system_prompt = state["system_prompt"]
    chat_history = state.get("chat_history", [])
    
    # Construct messages
    messages = [
        SystemMessage(content=f"{system_prompt}\n\nContexto relevante:\n{context}")
    ]
    
    # Add history
    for msg in chat_history:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        else:
            messages.append(AIMessage(content=msg["content"]))
            
    # Add current question
    messages.append(HumanMessage(content=question))
    
    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
    
    response = llm.invoke(messages)
    
    # Extract token usage if available
    tokens = 0
    if hasattr(response, 'response_metadata') and 'token_usage' in response.response_metadata:
        tokens = response.response_metadata['token_usage'].get('total_tokens', 0)
        
    return {"answer": response.content, "total_tokens": tokens}

# Build Graph
workflow = StateGraph(GraphState)

# Define nodes
workflow.add_node("retrieve", retrieve)
workflow.add_node("generate", generate)

# Define edges
workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

# Compile graph
rag_chain = workflow.compile()

def run_rag(question: str, system_prompt: str, faiss_index_path: str, chat_history: List[dict] = None):
    """
    Helper function to run the RAG pipeline
    """
    if chat_history is None:
        chat_history = []
        
    initial_state = {
        "question": question,
        "chat_history": chat_history,
        "system_prompt": system_prompt,
        "faiss_index_path": faiss_index_path,
        "context": "",
        "answer": "",
        "total_tokens": 0
    }
    
    result = rag_chain.invoke(initial_state)
    return {
        "answer": result["answer"],
        "tokens": result.get("total_tokens", 0)
    }
