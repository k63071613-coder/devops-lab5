from fastapi import FastAPI
from src.routers.user import router as user_router

app = FastAPI(title="DevOps Lab5 App")

app.include_router(user_router)
