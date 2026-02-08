from pydantic import BaseModel
from typing import Optional,List
from uuid import uuid4, UUID
from enum import Enum

class Gender(str,Enum):
    male="male"
    female="female"

class Role(str,Enum):
    admin="admin"
    user="user"
    student="student"

class User(BaseModel):
    id:Optional[UUID]=uuid4()
    firstName:str
    lastName:str
    gender:Gender
    roles:List[Role]

class UserUpdateRequest(BaseModel):
    firstName:Optional[str]=None
    lastName:Optional[str]=None
    roles:Optional[List[Role]]=None