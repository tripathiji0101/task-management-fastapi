from pydantic import BaseModel
from typing import Optional
class taskschema(BaseModel):
    title :str
    description : str
    is_completed :bool=True

class Taskresponseschema(BaseModel):
    #id:int
    title :str
    description : str
    is_completed :bool=True


class updateschema(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None
