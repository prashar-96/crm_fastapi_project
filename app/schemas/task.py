from pydantic import BaseModel


class TaskCreate(BaseModel):

    title: str

    description: str

    lead_id: int


class TaskResponse(TaskCreate):

    id: int

    status: str

    class Config:
        from_attributes = True

class TaskUpdate(BaseModel):

    title: str

    description: str

    status: str        