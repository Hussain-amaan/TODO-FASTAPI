from src.users.dtos import UserSchema
from sqlalchemy.orm import Session
from src.users.models import usermodel
from pwdlib import PasswordHash
from fastapi import HTTPException

password_hash=PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)


def register(body: UserSchema , db:Session):

    is_user = db.query(usermodel).filter(usermodel.username == body.username).first()

    if is_user:
        raise HTTPException(400,detail=" Username Already Exist ")

    is_user = db.query(usermodel).filter(usermodel.email == body.email).first()

    if is_user:
        raise HTTPException(400 , detail="Email Already Exist")

    hash_password=get_password_hash(body.password)

    new_user=usermodel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email= body.email
    )


    db.add(new_user)
    db.commit()
    db.refresh(new_user)


    return new_user
