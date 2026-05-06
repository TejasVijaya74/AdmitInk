from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from essay_agent.graph.state import AgentState

def critic_node(state: AgentState):
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    
    # Define the elite admissions rubric
    critic_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a Senior Admissions Dean at an Ivy League university. 
        Your task is to provide a ruthless but constructive critique of the student's essay.
        
        Evaluate based on these CRITICAL benchmarks:
        1. Introspection: Does the student show HOW they think, not just what they did?
        2. Specificity: Are there 'sensory' details that only this student could know?
        3. Red Flags: Identify clichés like "Since the dawn of time" or "Through hard work, I learned..."
        4. Tone: Does it sound like a 17-year-old or a polished corporate robot?
        
        Output your feedback as a bulleted list of 'Actionable Improvements'."""),
        ("human", "Draft to Critique: {essay_draft}\n\nOriginal Stories: {raw_stories}")
    ])
    
    chain = critic_prompt | llm
    response = chain.invoke({
        "essay_draft": state["essay_draft"],
        "raw_stories": state["raw_stories"]
    })
    
    # Extract feedback items (for production, use Pydantic for structured output)
    feedback_list = response.content.split("\n")
    
    # If feedback is too long, the workflow will loop back to the 'writer' node
    return {
        "critic_feedback": feedback_list,
        "messages": ["Admissions Critic finished evaluation."]
    }
