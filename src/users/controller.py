from src.users.dtos import UserSchema , loginSchema
from sqlalchemy.orm import Session 
from src.users.models import usermodel
from pwdlib import PasswordHash
from fastapi import HTTPException , status , Request , background_tasks
import jwt
from datetime import datetime , timedelta
from src.utils.settings import settings
from jwt.exceptions import InvalidTokenError
from src.utils.mail import send_email


password_hash=PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)


def verify_password(plain_password , hashed_password):
    return password_hash.verify( plain_password , hashed_password)

async def register(body: UserSchema , db:Session , bg_task:background_tasks):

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

    bg_task.add_task(send_email, [new_user.email])


    return new_user


def login_user(body:loginSchema , db:Session):

    user = db.query(usermodel).filter(usermodel.username == body.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=" You Entered Wrong Username")

    if not verify_password(body.password , user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=" You Entered Wrong Password")


    exp_time=datetime.now() +timedelta(minutes=settings.EXP_TIME)

    token= jwt.encode({"_id":user.id , "exp":exp_time} , settings.SECRET_KEY , settings.ALGORITHM)


    return {"token":token}


def is_authenticated(request: Request, db: Session):
    try:
        token = request.headers.get("Authorization")

        if not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authorization header missing"
            )

        if not token.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authorization header"
            )

        token = token.split(" ", 1)[1]

        data = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        user_id = data.get("_id")
        exp_time = data.get("exp")

        if exp_time is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )

        if datetime.now().timestamp() > exp_time:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token expired"
            )

        user = db.query(usermodel).filter(usermodel.id == user_id).first()

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )

        return user

    except InvalidTokenError:

        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )