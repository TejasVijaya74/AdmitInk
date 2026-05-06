import logging
import json

def log_agent_step(node_name: str, state: dict):
    # This feeds into LangSmith for later evaluation
    logging.info(f"Node: {node_name} | Phase: {state.get('phase')}")
    # Save a snapshot of the state to a local JSON for debugging
    with open(f"logs/session_{node_name}.json", "a") as f:
        json.dump(state, f)
        f.write("\n")
