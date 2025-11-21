from pydantic import BaseModel

class ResponseSchema(BaseModel):
    status_code: int 
    message: str 
    