from fastapi import FastAPI
from app.users.router import router as users_router
from app.auth.router import router as auth_router
from app.tasks.router import router as tasks_router

app = FastAPI(title="Task Manager API")

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(tasks_router)


@app.get("/api/health", tags=["System"])
async def health_check():
    return {"status": "ok"}
