from fastapi import APIRouter, Response, Body
from database.db import async_session
from database.repo import UserRepo
import json
from database.models import User

router = APIRouter()

@router.get("/")
async def read_root():
    user = UserRepo(async_session)
    result = await user.get_all_users()
    users_data = [{"id": user.id, "username": user.username} for user in result]
    return Response(json.dumps(users_data),200)

@router.post("/user")
async def post_user( 
    username: str = Body(...),  
    password: str = Body(...)
    ):
    user = UserRepo(async_session)
    result = await user.create_user(User(username=username,password=password))
    
    return Response(json.dumps({"status": "ok", "username" : result.username}),200)


@router.get("/user/{user_id}")
async def get_user(user_id):
    user = UserRepo(async_session)
    result = await user.get_user_by_id(id=user_id)
    return Response(json.dumps({"username": result.username,"password": result.password}),200)


@router.put("/user/{user_id}")
async def update_user(user_id,
                      username: str = Body(...),
                      password: str =  Body(...)
                      ):
    user = UserRepo(async_session)
    user_to_update = await user.update_user(id=user_id,username=username,password=password)
    result = user_to_update
    return Response(json.dumps(result),200)


@router.delete("/user/{user_id}")
async def delete_user(user_id):
    user = UserRepo(async_session)
    result = await user.delete_user(id=user_id)
    return Response(json.dumps(result),200)