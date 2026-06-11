from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database import Base


class Attachment(Base):

    __tablename__ = "attachments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    file_name = Column(
        String(255)
    )

    file_path = Column(
        String(500)
    )

    lead_id = Column(
        Integer,
        ForeignKey("leads.id")
    )

    uploaded_by = Column(
        Integer,
        ForeignKey("user.id")
    )

    lead = relationship(
        "Lead"
    )

    user = relationship(
        "User"
    )