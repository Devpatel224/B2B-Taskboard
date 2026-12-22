from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import setting
from app.core.database import engine ,Base
from app.api import tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Board API", description="B@B Task Board App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[setting.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(tasks.router)
