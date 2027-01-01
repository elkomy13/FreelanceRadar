from pydantic import BaseModel, Field
from typing import Literal




class MatchResult(BaseModel):
    matched: list[str]
    missing_must_have: list[str]
    missing_nice_to_have: list[str]
    score: int | None
    summary: str