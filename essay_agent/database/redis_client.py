import redis
import json
import os

# Connect to Redis (usually via Docker Compose in dev)
redis_db = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"), 
    port=6379, 
    db=0, 
    decode_responses=True
)

def save_session(session_id: str, state: dict):
    """Persist the current essay progress."""
    redis_db.set(f"session:{session_id}", json.dumps(state))

def load_session(session_id: str):
    """Retrieve the essay state for a returning student."""
    data = redis_db.get(f"session:{session_id}")
    return json.loads(data) if data else None

import os
from langgraph.checkpoint.redis import RedisSaver

# Production-grade Redis connection string
REDIS_URI = os.getenv("REDIS_URL", "redis://localhost:6379")

def get_checkpointer():
    """Provides a managed context for the Redis checkpointer."""
    # RedisSaver handles short-term thread memory automatically
    checkpointer = RedisSaver.from_conn_string(REDIS_URI)
    # Ensure indices are ready (only needed on first run)
    checkpointer.setup()
    return checkpointer
