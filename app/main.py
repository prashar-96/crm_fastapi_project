from fastapi import FastAPI
from app.database import engine, Base
from app.models import lead
from app.routers.lead import router as lead_router
from app.models import task
from app.routers.task import router as task_router
from app.models import attachment
from app.routers.attachment import router as attachment_router

from app.models import customer
from app.routers.customer import router as customer_router
from app.routers.auth import router as auth_router
from app.routers.dashboard import router as dashboard_router

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="CRM FastAPI Project"
)

app.include_router(customer_router)
app.include_router(auth_router)
app.include_router(lead_router)
app.include_router(dashboard_router)
app.include_router(task_router)
app.include_router(attachment_router)

@app.get("/")
def home():
    return {
        "message": "CRM FastAPI Project Running Successfully"
    }