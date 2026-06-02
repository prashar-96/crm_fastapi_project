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


async def send_welcome_email(
    email: EmailStr,
    username: str
):

    message = MessageSchema(

        subject="Welcome to CRM System",

        recipients=[email],

        body=f"""
        Hello {username},

        Welcome to our CRM system.

        Your account has been created successfully.

        Thanks,
        CRM Team
        """,

        subtype="plain"
    )

    fm = FastMail(conf)

    await fm.send_message(message)