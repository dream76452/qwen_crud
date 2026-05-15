from pydantic import BaseModel,Field
class ItemS(BaseModel):
    name:str=Field(...,min_length=1,max_length=100)
    description:str=Field(...,min_length=1,max_length=100)

class ItemResponse(BaseModel):
     id:int
     name:str
     description:str
     class Config:
          from_attributes=True