from dataclasses import dataclass 
from typing import List

@dataclass
class Decision:
    route: str
    confidence: float
    used_sources: List[str]
    used_tools: List[str]
    needs_clarification: bool
    final_answer: str