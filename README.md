# llmchat
FastAPI + SQLAlchemy + MySQL.

1. Run `schema.sql` in MySQL.
2. Copy `.env.example` to `.env` and fill in the values.
3. `pip install -r requirements.txt`
4. `uvicorn app.main:app --reload` and open http://127.0.0.1:8000/docs
