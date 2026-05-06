from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from essay_agent.graph.state import AgentState

def writer_node(state: AgentState):
    # Use Claude-3-5-Sonnet if possible, as it's currently superior for 'human' prose
    llm = ChatOpenAI(model="gpt-4o", temperature=0.8) 
    
    writer_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a Writing Mentor. Use the provided outline and the student's own words to write a first draft.
        
        VOICE RULES:
        - Use simple, active verbs. 
        - Avoid 'flowery' language or corporate buzzwords (e.g., 'transformative', 'plethora').
        - Incorporate specific sensory details (smells, sounds, textures) from the raw stories.
        - The tone should be humble, reflective, and slightly vulnerable.
        """),
        ("human", "Outline: {outline}\n\nSpecific Details to include: {raw_stories}")
    ])
    
    chain = writer_prompt | llm
    draft_response = chain.invoke({
        "outline": state["outline"],
        "raw_stories": state["raw_stories"]
    })
    
    return {
        "essay_draft": draft_response.content,
        "messages": ["First draft generated based on the strategic outline."]
    }
