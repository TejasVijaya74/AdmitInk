import pytest
from essay_agent.agents.critic import critic_node

def test_critic_flags_cliches():
    state = {
        "essay_draft": "Since the dawn of time, I have been a leader. I delve into sports.",
        "raw_stories": ["I play football"]
    }
    result = critic_node(state)
    # Check if 'cliché' or 'red flag' is mentioned in feedback
    assert any("cliché" in f.lower() for f in result["critic_feedback"])
