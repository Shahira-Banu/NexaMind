
from fastapi import FastAPI

from app.db.database import test_database_connection
from app.api.documents import router as documents_router

app = FastAPI(
    title="NexaMind",
    description="Cloud-Powered Enterprise AI Intelligence Platform",
    version="1.0.0"
)

app.include_router(documents_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to NexaMind!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "project": "NexaMind",
        "status": "healthy"
    }


@app.get("/db-check")
def database_check():
    result = test_database_connection()

    return {
        "database": "PostgreSQL",
        "status": "connected",
        "test_query_result": result
    }
