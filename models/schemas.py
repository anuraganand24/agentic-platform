from typing import List, Dict, Optional
from pydantic import BaseModel


# Task is a single task that an agent can perform
class Task(BaseModel):
    id: str
    type: str  # "llm" | "tool"
    input: str
    depends_on: Optional[List[str]] = [] 


# AgentRequest is a request to an agent
class AgentRequest(BaseModel):
    tasks: List[Task]
