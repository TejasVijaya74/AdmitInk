from typing import TypedDict, List, Annotated
import operator

class AgentState(TypedDict):
    # Annotated with operator.add allows messages to append instead of overwrite
    messages: Annotated[List[str], operator.add]
    raw_stories: List[str]
    outline: str
    essay_draft: str
    critic_feedback: List[str]
    phase: str  # 'mining', 'structuring', 'drafting', 'critiquing'
    revision_count: int
