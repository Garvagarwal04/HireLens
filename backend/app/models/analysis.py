from datetime import datetime
from sqlalchemy import Text, Float, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from ..database import Base

class Analysis(Base):
    __tablename__ = "analyses"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    resume_id: Mapped[int] = mapped_column(ForeignKey("resumes.id", ondelete="CASCADE"))
    job_description: Mapped[str] = mapped_column(Text)
    match_score: Mapped[float] = mapped_column(Float)
    matching_skills: Mapped[str] = mapped_column(Text)
    missing_skills: Mapped[str] = mapped_column(Text)
    explanation: Mapped[str] = mapped_column(Text)
    suggestions: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
