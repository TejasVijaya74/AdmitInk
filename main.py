from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from essay_agent.graph.workflow import create_essay_workflow
from essay_agent.database.redis_client import get_checkpointer

app = FastAPI(title="AI Essay Agent API")

# Define the expected request format
class EssayRequest(BaseModel):
    user_id: str
    message: str

@app.post("/chat")
async def chat_with_agent(request: EssayRequest):
    # 1. Initialize the workflow with the Redis checkpointer
    with get_checkpointer() as checkpointer:
        app_workflow = create_essay_workflow().compile(checkpointer=checkpointer)
        
        # 2. Config defines which 'thread' (student) we are talking to
        config = {"configurable": {"thread_id": request.user_id}}
        
        # 3. Invoke the graph
        # LangGraph will automatically load the last state from Redis for this user_id
        input_state = {"messages": [request.message]}
        try:
            final_state = await app_workflow.ainvoke(input_state, config=config)
            
            # Return the latest message from the agent (Miner, Writer, or Critic)
            return {
                "response": final_state["messages"][-1],
                "phase": final_state.get("phase", "unknown"),
                "status": "success"
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
