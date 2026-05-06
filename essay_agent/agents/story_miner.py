from langchain_openai import ChatOpenAI
from essay_agent.graph.state import AgentState

def story_miner_node(state: AgentState):
    llm = ChatOpenAI(model="gpt-4o")
    # Prompt logic here to interview or process raw stories
    response = llm.invoke(f"Extract key emotional pivot points from: {state['messages'][-1]}")
    
    return {
        "raw_stories": [response.content],
        "messages": ["Story Miner identified key narrative arcs."],
        "phase": "structuring"
    }
