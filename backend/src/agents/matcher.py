from crewai.flow.flow import Flow, start, listen, router
from pydantic import BaseModel


from agents.prompts import PromptTemplates
from stores.llm.providers.OllamaProvider import OllamaProvider

from schemas.match import MatchResult




class Matcher(BaseModel):

    
    def __init__(self):
        pass




    # def get_project_skills(self, description: str) :
    #     """
    #     Extract the required skills from the project description.
    #     """


    #     skills_extractor_prompt = PromptTemplates.SKILLS_EXTRACTOR_PrOMPT
    #     result = OllamaProvider().generate_response(
    #         system_prompt=skills_extractor_prompt,
    #         text=description,
    #         schema=SkillsExtractionSchema
    #     )

    #     print(f"result from LLM: {result}")

    #     skills = result.skills

    #     print(f"Extracted skills from project description using LLM: {skills}")
            
            

    #     return skills







    def match_freelancer_to_project(self, freelancer: dict, project: dict):
        """
        based on the project description and required check the match between this freelancer and the project.
        """

        matcher_system_prompt = PromptTemplates.MATCHER_SYSTEM_PROMPT
        matcher_user_prompt = PromptTemplates.MATCHER_USER_PROMPT.format(
            job_description=project["description"],
            user_skills=", ".join(freelancer["skills"]),
            user_projects="\n".join([f"{p['title']}: {p['description']}" for p in freelancer["projects"]])
        )

        result = OllamaProvider().generate_response(
            system_prompt=matcher_system_prompt,
            text=matcher_user_prompt,
            schema=MatchResult
        )



        return result











