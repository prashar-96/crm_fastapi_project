import time
from fastapi import APIRouter, Depends
import json

from app.redis_client import redis_client

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db

from app.models.customer import Customer
from app.models.lead import Lead
from app.models.user import User

from app.auth.oauth2 import get_current_user


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/stats")
def dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    start_time = time.time()
    # Check Redis First
    cached_data = redis_client.get("dashboard_stats")

    if cached_data:
        print(" DATA FROM REDIS")
        data = json.loads(cached_data)
        data["execution_time"] = round(time.time() - start_time, 6)

        return data

    print(" DATA FROM POSTGRES")

    total_customers = db.query(
        func.count(Customer.id)
    ).scalar()

    total_leads = db.query(
        func.count(Lead.id)
    ).scalar()

    new_leads = db.query(
        func.count(Lead.id)
    ).filter(
        Lead.status == "new"
    ).scalar()

    closed_leads = db.query(
        func.count(Lead.id)
    ).filter(
        Lead.status == "closed"
    ).scalar()

    total_revenue = db.query(
        func.sum(Lead.value)
    ).scalar()

    response = {
    "total_customers": total_customers,
    "total_leads": total_leads,
    "new_leads": new_leads,
    "closed_leads": closed_leads,
    "total_revenue": total_revenue,
    "execution_time": round(time.time() - start_time, 6)

    }

    print("SAVING TO REDIS")

    redis_client.setex(
        "dashboard_stats",
        60,
        json.dumps(response)
    )

    return response