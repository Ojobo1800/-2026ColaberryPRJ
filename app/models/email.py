from pydantic import BaseModel

class Email(BaseModel):
    id: int
    subject: str
    body: str