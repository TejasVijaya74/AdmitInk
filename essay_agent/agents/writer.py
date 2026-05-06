import os
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from essay_agent.graph.state import AgentState

def writer_node(state: AgentState):
    # Initialize Claude 3.5 Sonnet via Anthropic
    # Note: Ensure ANTHROPIC_API_KEY is in your .env file
    llm = ChatAnthropic(
        model="claude-3-5-sonnet-20240620", 
        temperature=0.7,
        max_tokens=2000
    )
    
    writer_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a Writing Mentor specializing in elite university admissions. 
        Your goal is to write a draft that sounds like a reflective, vulnerable 17-year-old.
        
        STRICT GUIDELINES:
        1. NO AI CLICHÉS: Do not use words like 'tapestry', 'delve', 'testament', or 'at its core'.
        2. VOICE: Use the student's own sensory details and exact phrases from the raw stories.
        3. READABILITY: Aim for a clear, natural flow. Avoid overly long, flowery sentences.
        4. STRUCTURE: Follow the approved outline precisely."""),
        ("human", "Outline: {outline}\n\nRaw Memories/Phrases to use: {raw_stories}")
    ])
    
    chain = writer_prompt | llm
    draft_response = chain.invoke({
        "outline": state["outline"],
        "raw_stories": state["raw_stories"]
    })
    
    return {
        "essay_draft": draft_response.content,
        "messages": ["Draft generated using Claude 3.5 Sonnet for better voice preservation."]
    }

