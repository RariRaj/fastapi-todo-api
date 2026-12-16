from fastapi import FastAPI

app = FastAPI(
    title="To-Do List API",
    description="A REST API for managing daily tasks",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to To-Do List API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }