from langgraph.graph import StateGraph, END
from essay_agent.graph.state import AgentState
from essay_agent.agents.story_miner import story_miner_node
from essay_agent.agents.architect import architect_node
from essay_agent.agents.writer import writer_node
from essay_agent.agents.critic import critic_node
from essay_agent.database.redis_client import get_checkpointer

def create_essay_workflow():
    # 1. Initialize the Graph with our shared state
    workflow = StateGraph(AgentState)

    # 2. Add all the functional nodes
    workflow.add_node("miner", story_miner_node)
    workflow.add_node("architect", architect_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("critic", critic_node)

    # 3. Set the Entry Point (where the conversation starts)
    workflow.set_entry_point("miner")

    # 4. Define Linear Edges
    # Once mining is done, always go to architecture
    workflow.add_edge("miner", "architect")
    
    # Once architecture is done, go to drafting
    workflow.add_edge("architect", "writer")
    
    # Once a draft is written, always send to the critic
    workflow.add_edge("writer", "critic")

    # 5. Define Conditional Logic (The Feedback Loop)
    def router(state: AgentState):
        # If the critic finds more than 2 major issues, loop back to the writer
        if len(state.get("critic_feedback", [])) > 2:
            return "rewrite"
        # Otherwise, we are finished
        return "finish"

    workflow.add_conditional_edges(
        "critic",
        router,
        {
            "rewrite": "writer",
            "finish": END
        }
    )

    # 6. Compile with Persistence (Redis)
    # The checkpointer allows the agent to remember the student across sessions
    checkpointer = get_checkpointer()
    
    # Optional: interrupt_before=["writer"] allows a human to check the outline first
    return workflow.compile(checkpointer=checkpointer)

# Standard instance for importing into main.py
essay_app = create_essay_workflow()



