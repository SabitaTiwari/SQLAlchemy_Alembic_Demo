from fastapi import FastAPI

from app.routes import users, tasks, categories


app = FastAPI(
    title="SQLAlchemy Alembic Demo",
    description="A small backend demo using SQLAlchemy, and Alembic",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "SQLAlchemy + Alembic demo is running"
    }


app.include_router(users.router)
app.include_router(tasks.router)
app.include_router(categories.router)