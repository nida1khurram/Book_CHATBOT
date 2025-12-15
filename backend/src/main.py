from dotenv import load_dotenv

from fastapi import FastAPI
from .database import Base, engine
from .api import user
from .api import translation # Import the translation router
from . import models

load_dotenv()

app = FastAPI()

# Create database tables
@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)

app.include_router(user.router, prefix="/user", tags=["user"])
app.include_router(translation.router, prefix="/translate", tags=["translation"]) # Include the translation router

@app.get("/")
async def read_root():
    return {"message": "Welcome to the AI-Native Textbook Backend!"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}