from pydantic import BaseModel


class UserSchema(BaseModel):

    name:str
    username:str
    password:str
    email:str

class userresponseschema(BaseModel):

    name:str
    username:str
    email:str


class loginSchema(BaseModel):

    username:str
    password:str    