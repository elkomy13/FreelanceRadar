from agents.matcher import Matcher
from fastapi import APIRouter
from controllers.MatchingController import MatchingController


match_router = APIRouter()

@match_router.post("/match")
def match_freelancer_to_project():

    match_controller = MatchingController()
    match_result = match_controller.get_match_result()

    return match_result

