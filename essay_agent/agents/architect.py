from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from essay_agent.graph.state import AgentState

def architect_node(state: AgentState):
    llm = ChatOpenAI(model="gpt-4o", temperature=0.2)
    
    # We define specific archetypes to give the LLM structural constraints
    architect_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a Narrative Strategist. Your goal is to organize raw student anecdotes into a high-impact essay outline.
        
        CHOOSE ONE ARCHETYPE:
        1. The Phoenix: Overcoming a specific failure or hardship.
        2. The Curiosity Quest: A deep dive into an intellectual obsession.
        3. The Bridge: Connecting two seemingly unrelated parts of the student's identity.

        OUTLINE FORMAT:
        - The Hook: A sensory scene from the raw stories.
        - The Inciting Incident: The moment things changed.
        - The Internal Shift: The student's realization/growth.
        - The Future Vision: How this connects to their goals at university.
        """),
        ("human", "Raw Stories extracted: {raw_stories}")
    ])
    
    chain = architect_prompt | llm
    outline_response = chain.invoke({"raw_stories": state["raw_stories"]})
    
    return {
        "outline": outline_response.content,
        "messages": ["Architect has created a strategic outline."],
        "phase": "drafting"
    }
