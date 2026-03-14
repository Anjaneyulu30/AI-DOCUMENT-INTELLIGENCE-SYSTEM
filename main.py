from fastapi import FastAPI
from routes import router

app = FastAPI(
    title="AI Technical Assistant"
)

app.include_router(router)