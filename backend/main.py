from fastapi import FastAPI
from backend.routes import questions, submissions, analytics

app = FastAPI()

app.include_router(questions.router)
app.include_router(submissions.router)
app.include_router(analytics.router)

@app.get("/")
def home():
    return {"message": "JARVIS Study System Running"}