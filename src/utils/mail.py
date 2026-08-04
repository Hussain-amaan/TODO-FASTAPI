import email

from fastapi import FastAPI
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from pydantic import BaseModel, EmailStr
from typing import List

app = FastAPI()


class EmailSchema(BaseModel):
    email: List[EmailStr]


conf = ConnectionConfig(
    MAIL_USERNAME="your_username",
    MAIL_PASSWORD="your_password",
    MAIL_FROM="your_email@example.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_TLS=True,
    MAIL_SSL=False
    )



@app.post("/send_mail")
async def send_email(emails: list[str]):

    html = """<p> Hi , Thanks for Registration. Our Team will contact you soon.</p>""" 
    message = MessageSchema(
    subject="Registration Confirmation",
    recipients=emails,

    body=html,
    subtype="html"
    )
    fm = FastMail(conf)
    await fm.send_message(message)
    return {"message": "email has been sent"}