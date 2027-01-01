from fastapi import FastAPI
from app.database import engine , Base
from app.routers import auth , visits , targets ,organizations

from app.models import  user , doctor ,visit , healthcare_target , organization

Base.metadata.create_all(bind=engine)

app=FastAPI(title="MedTrack congo")
app.include_router(auth.router)
app.include_router(visits.router)
app.include_router(targets.router)
app.include_router(organizations.router)

@app.get("/")
def read_route():
    return {"Medtrack congo is running enough"}
