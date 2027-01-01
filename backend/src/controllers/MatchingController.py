from agents.matcher import Matcher

class MatchingController:


  def __init__(self):

    self.matcher = Matcher()


    self.mock_data ={

       "project": {
            "title": "Web Developer Needed for React and Node.js Project",
            "description": "We are looking for a skilled web developer with experience in React and Node.js. The ideal candidate should have a strong understanding of front-end technologies, responsive design, and RESTful APIs. Experience with cloud services like AWS or Azure is a plus."
        },

        "freelancer": {
            "name": "John Doe",
            "skills": ["React", "Node.js", "JavaScript", "HTML", "CSS"],
            "experience": 5,
            "projects": [
                {
                    "title": "E-commerce Website",
                    "description": "Developed a full-stack e-commerce website using React and Node.js, implementing features like user authentication, product catalog, and shopping cart."
                },
                {
                    "title": "Portfolio Website",
                    "description": "Created a personal portfolio website to showcase web development projects, utilizing responsive design principles and modern front-end technologies."
                }
            ]
     }

    }



  def get_match_result(self):
    
      freelancer = self.mock_data["freelancer"]
      project = self.mock_data["project"]

      match_result = self.matcher.match_freelancer_to_project(freelancer, project)

      return match_result







