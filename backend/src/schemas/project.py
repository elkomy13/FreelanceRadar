from pydantic import BaseModel
from typing import List

class ProjectSchema(BaseModel):
    title: str
    description: str


class SkillsExtractionSchema(BaseModel):
    skills: List[str]