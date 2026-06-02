from pydantic import BaseModel, EmailStr
from app.schemas.lead import LeadResponse


class CustomerBase(BaseModel):

    name: str
    email: EmailStr
    phone: str


class CustomerCreate(CustomerBase):

    pass


class CustomerResponse(CustomerBase):

    id: int

    class Config:

        from_attributes = True

class CustomerWithLeads(CustomerResponse):

    leads: list[LeadResponse] = []        