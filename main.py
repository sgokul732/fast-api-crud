from fastapi import FastAPI, HTTPException
from typing import Optional
import uvicorn
from pydantic import BaseModel
from models import User, UserUpdateRequest
from models import Gender
from models import Role
from uuid import uuid4, UUID
from typing import List
app = FastAPI()

db:List[User]=[
    User(id=uuid4(),firstName='ram',lastName='raj',gender=Gender.male, roles=[Role.admin])
]


@app.get("/")
def index():
    return {"msg":"APi is working"}

@app.get("/about")
def about():
    return {"msg":"about page"}

@app.get("/user/{id}")
def id(id:int,limit:Optional[int]=None):
    return {"data":{"id": id,"limit":limit}}

class Request(BaseModel):
    name:str
    age:int
    email:str
@app.post("/")
def index(req:Request):
    return {"Request":req}

@app.get("/api/users")
def users():
    return db

@app.post("/api/users")
def addUser(req:User):
    db.append(req)
    return {"id":req.id}

@app.put("/api/users/{id}")
def updateUser(req:UserUpdateRequest, id:UUID):
    for ele in db:
        if id==ele.id:
            if req.firstName is not None:
                ele.firstName=req.firstName
            if req.lastName is not None:
                ele.lastName=req.lastName
            if req.roles is not None:
                ele.roles=req.roles
            return db
    raise HTTPException(status_code=404,detail=f"User with id {id} does not exist")

@app.delete("/api/users/{id}")
def deleteUser( id:UUID):
    for ele in db:
        if id==ele.id:
            db.remove(ele)
            return {"msg":"deleted"}
    raise HTTPException(status_code=404,detail=f"User with id {id} does not exist")
    


if __name__ == '__main__':
    uvicorn.run(f"{Path(__file__).stem}:app", host="127.0.0.1", port=8888, reload=True)