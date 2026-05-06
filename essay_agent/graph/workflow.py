from langgraph.graph import StateGraph, END
from essay_agent.graph.state import AgentState
from essay_agent.agents.story_miner import story_miner_node
from essay_agent.agents.architect import architect_node
from essay_agent.agents.writer import writer_node
from essay_agent.agents.critic import critic_node

def create_essay_workflow():
    workflow = StateGraph(AgentState)


    # In your workflow definition:
    workflow.add_conditional_edges(
    "critic",
    should_continue,
    {
        "writer": "writer",
        "end": END
    }
        )

    # Add Nodes
    workflow.add_node("miner", story_miner_node)
    workflow.add_node("architect", architect_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("critic", critic_node)

    # Set Entry Point
    workflow.set_entry_point("miner")

    # Define Transitions (Edges)
    workflow.add_edge("miner", "architect")
    workflow.add_edge("architect", "writer")
    workflow.add_edge("writer", "critic")

    # Conditional logic: If Critic finds red flags, go back to Writer
    workflow.add_conditional_edges(
        "critic",
        lambda state: "writer" if len(state['critic_feedback']) > 3 else END
    )

    return workflow.compile()

def should_continue(state: AgentState):
    # Logic to decide if we exit or revise
    if len(state["critic_feedback"]) > 3:
        return "writer"  # Send back for revision
    return "end"



