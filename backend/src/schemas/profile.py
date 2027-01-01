from pydantic import BaseModel
from typing import List

from schemas.project import ProjectSchema





class FreelancerProfileSchema(BaseModel):
    id: int
    name: str
    skills: List[str]
    experience: int
    projects: List[ProjectSchema]
