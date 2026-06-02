from fastapi_mail import (
    FastMail,
    MessageSchema,
    ConnectionConfig
)

from pydantic import EmailStr

import os

from dotenv import load_dotenv

load_dotenv()

conf = ConnectionConfig(
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
    MAIL_FROM=os.getenv("MAIL_FROM"),
    MAIL_PORT=int(os.getenv("MAIL_PORT")),
    MAIL_SERVER=os.getenv("MAIL_SERVER"),
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True
)


async def send_password_reset_email(
    email: EmailStr,
    reset_token: str
):

    message = MessageSchema(
        subject="Password Reset Request",

        recipients=[email],

        body=f"""
Hello,

Use this token to reset your password:

{reset_token}

This token will expire in 15 minutes.

CRM Team
""",

        subtype="plain"
    )

    fm = FastMail(conf)

    await fm.send_message(message)