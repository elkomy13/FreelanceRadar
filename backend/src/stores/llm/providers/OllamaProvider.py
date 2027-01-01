import os
from typing import TypeVar, Type, Optional, Any
from ollama import chat
from pydantic import BaseModel
from config.config import config


# Type Variable (TypeVar) in Python. It's used for Generic Programming, 
# allowing you to write reusable functions and classes that work with different data types while preserving type information.
# it means T can represent any type, but that type must be BaseModel or a subclass of BaseModel.
T = TypeVar("T", bound=BaseModel)



class OllamaProvider:
    def __init__(self):
        self.ollama_model = config["ollama"]["model"]
        pass



    def generate_response(
        self,
        system_prompt: str,
        text: str,
        schema: Type[T],
    ) -> T:

        # Generate JSON schema for Ollama
        json_schema = schema.model_json_schema()

 

        # Generate response
        response = chat(
            model=self.ollama_model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            format=json_schema
        )

        # Validate response against Pydantic schema
        result = schema.model_validate_json(
            response.message.content
        )

        return result












