from pydantic import BaseModel

class LoginSuccessResponse(BaseModel):
    token: str 