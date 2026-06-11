from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database import Base


class Lead(Base):

    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String)

    source = Column(String)

    value = Column(Integer)

    status = Column(String, default="new")
    priority = Column(String, default="medium")

    customer_id = Column(
        Integer,
        ForeignKey("customers.id")
    )

    customer = relationship(
        "Customer",
        back_populates="leads"
    )
    tasks = relationship(
        "Task",
        back_populates="lead"
    )
    attachments = relationship(
        "Attachment"
   )
    
    