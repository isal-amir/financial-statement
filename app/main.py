from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Financial PDF Extractor")

app.include_router(router) # mendaftarkan endpoints yang di routes.py

@app.get("/health")
def health():
    return {"status": "ok"}