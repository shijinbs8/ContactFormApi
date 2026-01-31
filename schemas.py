from pydantic import BaseModel


class ContactCreate(BaseModel):
    name:str
    email:str
    message:str

class ContactResponse(ContactCreate):
    id:int
    class Config:
        orm_mode= True
