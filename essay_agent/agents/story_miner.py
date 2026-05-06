from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from essay_agent.graph.state import AgentState

# Define structured output to handle the interview state
class InterviewResponse(BaseModel):
    is_sufficient: bool = Field(description="True if we have enough sensory detail to build an essay.")
    suggested_question: str = Field(description="The next question to ask the student if details are lacking.")
    extracted_details: list[str] = Field(description="List of concrete details extracted so far.")

def story_miner_node(state: AgentState):
    # We use a lower temperature for extraction but a higher one for creative questioning
    llm = ChatOpenAI(model="gpt-4o", temperature=0.7).with_structured_output(InterviewResponse)
    
    # Analyze the conversation history
    context = "\n".join(state["messages"])
    
    prompt = f"""
    You are a world-class narrative interviewer. Your goal is to 'mine' for 
    specific, sensory details from the student's life. 
    
    Current Progress: {context}
    
    RULES:
    1. If the student is vague (e.g., 'I worked hard'), ask for a specific 10-minute moment.
    2. Focus on SENSES: What did it smell, sound, or feel like?
    3. If you have 3+ concrete, unique anecdotes, set is_sufficient to True.
    """
    
    analysis = llm.invoke(prompt)
    
    if not analysis.is_sufficient:
        # Stay in the mining phase by updating the messages
        return {
            "messages": [analysis.suggested_question],
            "phase": "mining"
        }
    else:
        # Move to the next node (Architect)
        return {
            "raw_stories": analysis.extracted_details,
            "messages": ["Story mining complete. Proceeding to structure."],
            "phase": "structuring"
        }
