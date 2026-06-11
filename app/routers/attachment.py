import os
import shutil

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    Form
)

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.attachment import Attachment
from app.models.user import User
from fastapi.responses import FileResponse
from fastapi import HTTPException

from app.schemas.attachment import AttachmentResponse

# from app.auth.oauth2 import get_current_user
from app.auth.oauth2 import (
    get_current_user,
    admin_required
)


router = APIRouter(
    prefix="/attachments",
    tags=["Attachments"]
)
@router.post(
    "/upload",
    response_model=AttachmentResponse
)
def upload_file(
    lead_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    upload_dir = "uploads"

    os.makedirs(
        upload_dir,
        exist_ok=True
   )

    file_path = os.path.join(
        upload_dir,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    attachment = Attachment(
        file_name=file.filename,
        file_path=file_path,
        lead_id=lead_id,
        uploaded_by=current_user.id
    )

    db.add(attachment)

    db.commit()

    db.refresh(attachment)

    return attachment

@router.get("/download/{attachment_id}")
def download_file(
    attachment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    attachment = db.query(
        Attachment
    ).filter(
        Attachment.id == attachment_id
    ).first()

    if not attachment:
        raise HTTPException(
            status_code=404,
            detail="Attachment not found"
        )

    if not os.path.exists(
        attachment.file_path
    ):
        raise HTTPException(
            status_code=404,
            detail="File not found on server"
        )

    return FileResponse(
        path=attachment.file_path,
        filename=attachment.file_name,
        media_type="application/octet-stream"
   )

@router.delete("/{attachment_id}")
def delete_attachment(
    attachment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)
):

    attachment = db.query(
        Attachment
    ).filter(
        Attachment.id == attachment_id
    ).first()

    if not attachment:
        raise HTTPException(
            status_code=404,
            detail="Attachment not found"
        )

    if os.path.exists(
        attachment.file_path
    ):
        os.remove(
            attachment.file_path
        )

    db.delete(attachment)

    db.commit()

    return {
        "message": "Attachment deleted successfully"
    }        