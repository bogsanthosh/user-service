from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List

app = FastAPI(title="User Service", version="1.0.0")

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: int

class User(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int

users = {
    1: User(id=1, name="Santhosh", email="santhosh@example.com", age=40)
}

@app.get("/health")
def health():
    return {"status": "UP"}

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return users[user_id]

@app.post("/users", status_code=201, response_model=User)
def create_user(payload: UserCreate):
    if payload.age < 18:
        raise HTTPException(status_code=400, detail="User must be adult")
    new_id = max(users.keys()) + 1
    user = User(id=new_id, **payload.model_dump())
    users[new_id] = user
    return user

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    del users[user_id]
    return {"deleted": True}
