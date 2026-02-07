from fastapi import FastAPI
from app.api.routes import aaoifi_compliance

app=FastAPI(
    title="RizqAdvisor API",
    description="Sharia-Compliance Stock Screening",
    version="1.0.0"
)

app.include_router(aaoifi_compliance.router)

@app.get("/")
async def root():
    return {"message": "Rizq Advisor API"}