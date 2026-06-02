from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.lead import Lead
from app.models.customer import Customer
from app.models.user import User

from app.schemas.lead import (
    LeadCreate,
    LeadResponse
)

from app.auth.oauth2 import (
    get_current_user,
    admin_required
)


router = APIRouter(
    prefix="/leads",
    tags=["Leads"]
)

# TODO: Redis cache invalidation
@router.post("/", response_model=LeadResponse)
def create_lead(
    lead: LeadCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)
):

    customer = db.query(Customer).filter(
        Customer.id == lead.customer_id
    ).first()

    if not customer:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    new_lead = Lead(
        title=lead.title,
        source=lead.source,
        value=lead.value,
        status=lead.status,
        customer_id=lead.customer_id
    )

    db.add(new_lead)

    db.commit()

    db.refresh(new_lead)

    return new_lead