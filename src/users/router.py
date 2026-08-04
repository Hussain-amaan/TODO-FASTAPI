from fastapi import APIRouter , Depends , status , Request , background_tasks
from sqlalchemy.orm import Session
from src.users.dtos import UserSchema , userresponseschema , loginSchema
from src.utils.db import get_db
from src.users import  controller



user_routes= APIRouter(prefix="/user")


@user_routes.post("/register", response_model=userresponseschema , status_code=status.HTTP_201_CREATED)
async def register(body:UserSchema ,bg_task:background_tasks , db:Session=Depends(get_db)):
    return  await controller.register(body ,db , bg_task )

@user_routes.post("/login", status_code=status.HTTP_200_OK)
def login(body:loginSchema , db:Session=Depends(get_db)):
    return controller.login_user(body , db )



@user_routes.get("/is_auth",response_model=userresponseschema, status_code=status.HTTP_200_OK)
def is_authenticated(request:Request , db:Session = Depends(get_db)):
    return controller.is_authenticated(request , db )