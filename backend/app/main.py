from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import logs, insights, auth

app = FastAPI(
    title="NeuroShift API",
    description="AI-Powered Behavioural Intelligence & Habit Transformation System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(logs.router)
app.include_router(insights.router)

@app.get("/")
def root():
    return {"status": "online", "service": "NeuroShift Behavioural Intelligence Engine"}