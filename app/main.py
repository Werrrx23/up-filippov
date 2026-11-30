from fastapi import FastAPI
from app.core.database import Base, engine
from app.users.models import User
from app.tasks.models import Task
from app.auth.models import AuthSession

from app.users.router import router as users_router
from app.auth.router import router as auth_router
from app.tasks.router import router as tasks_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Менеджер задач API")

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(tasks_router)


@app.get("/api/health", tags=["System"])
async def health_check():
    return {"status": "ok"}
