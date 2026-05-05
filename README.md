# FastAPI + Async SQLAlchemy + Alembic Demo

This is a small backend demo project built with **FastAPI**, **SQLAlchemy**, and **Alembic**.

The project demonstrates how to:

- Build REST APIs using FastAPI
- Use SQLAlchemy ORM models
- Use an asynchronous SQLAlchemy engine
- Manage database sessions with `AsyncSession`
- Perform CRUD operations
- Use Alembic for database migrations
- Work with SQLite for local development

---

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- Alembic
- SQLite
- Pydantic
- Uvicorn
- aiosqlite

---

## Project Structure

```text
sqlalchemy_alembic_demo/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── main.py
│   │
│   └── routes/
│       ├── __init__.py
│       ├── users.py
│       └── tasks.py
│
├── alembic/
│   ├── env.py
│   └── versions/
│
├── alembic.ini
├── requirements.txt
├── .gitignore
└── README.
Setup Instructions
1. Clone the repository
git clone <your-repository-url>
cd sqlalchemy_alembic_demo
2. Create a virtual environment
python -m venv venv

Activate it.

For Windows:

venv\Scripts\activate

For macOS/Linux:

source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Apply database migrations
alembic upgrade head

This creates or updates the SQLite database based on Alembic migration files.

5. Run the FastAPI server
python -m uvicorn app.main:app --reload

Open the API documentation:

http://127.0.0.1:8000/docs

