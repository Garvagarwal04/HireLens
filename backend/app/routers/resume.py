import os, uuid
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, Header
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.resume import Resume
from ..services.auth import get_user_id
from ..services.pdf_parser import extract_pdf_text
from ..config import UPLOAD_DIR

router = APIRouter(prefix="/api/resumes", tags=["Resumes"])
os.makedirs(UPLOAD_DIR, exist_ok=True)

def current_user(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(401, "Invalid authorization header")
    try: return get_user_id(authorization.split(" ",1)[1])
    except ValueError: raise HTTPException(401, "Invalid token")

@router.post("/upload")
def upload_resume(file: UploadFile = File(...), user_id: int = Depends(current_user), db: Session = Depends(get_db)):
    if file.content_type != "application/pdf":
        raise HTTPException(400, "Only PDF files are supported")
    filename = f"{uuid.uuid4().hex}.pdf"
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, "wb") as f:
        f.write(file.file.read())
    try:
        text = extract_pdf_text(path)
    except Exception as e:
        if os.path.exists(path): os.remove(path)
        raise HTTPException(400, str(e))
    resume = Resume(user_id=user_id, filename=file.filename or "resume.pdf", text=text)
    db.add(resume); db.commit(); db.refresh(resume)
    return {"id": resume.id, "filename": resume.filename, "text_length": len(text)}
