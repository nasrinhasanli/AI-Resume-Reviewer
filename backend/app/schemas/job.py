from pydantic import BaseModel
from datetime import date


class JobCreate(BaseModel):
    title: str
    description: str
    deadline: date