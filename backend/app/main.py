from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .models.user import User
from .models.resume import Resume
from .models.analysis import Analysis
from .routers import auth, resume, analysis

Base.metadata.create_all(bind=engine)
app = FastAPI(title="HireLens API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(auth.router)
app.include_router(resume.router)
app.include_router(analysis.router)

@app.get("/")
def root(): return {"message": "HireLens API is running"}

@app.get("/health")
def health(): return {"status": "ok"}
