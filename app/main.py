from fastapi import FastAPI

from app.api import users

app = FastAPI(title="llmchat")
app.include_router(users.router)


@app.get("/")
def health():
    return {"status": "ok"}
