from pydantic import BaseModel
from typing import List



class ProjectSchema(BaseModel):
    title: str
    description: str
    project_skills: List[str]
  

class FreelancerProfileSchema(BaseModel):
    id: int
    name: str
    skills: List[str]
    experience: int
    projects: List[ProjectSchema]
