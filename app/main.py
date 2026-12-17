from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.models import Task
from app.routers.tasks import router as tasks_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    try:
        yield
    finally:
        engine.dispose()


app = FastAPI(
    title="To-Do List API",
    description="A REST API for managing daily tasks",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(tasks_router)


@app.get("/")
def home():
    return {"message": "Welcome to To-Do List API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}