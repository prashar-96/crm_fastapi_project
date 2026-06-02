from pydantic import BaseModel


class LeadBase(BaseModel):

    title: str
    source: str
    value: int
    status: str


class LeadCreate(LeadBase):

    customer_id: int


class LeadResponse(LeadBase):

    id: int
    customer_id: int

    class Config:

        from_attributes = True