from fastapi import FastAPI
from essay_agent.graph.workflow import create_essay_workflow

app = FastAPI()
essay_app = create_essay_workflow()

@app.post("/generate")
async def start_essay_process(user_input: str):
    initial_state = {
        "messages": [user_input],
        "raw_stories": [],
        "phase": "mining"
    }
    
    # Run the agentic workflow
    final_output = essay_app.invoke(initial_state)
    return final_output
