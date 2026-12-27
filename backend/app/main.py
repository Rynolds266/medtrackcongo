from fastapi import FastAPI
from app.database import engine , Base
from app.routers import auth

from app.models import  user , doctor ,visit

Base.metadata.create_all(bind=engine)

app=FastAPI(title="MedTrack congo")
app.include_router(auth.router)

@app.get("/")
def read_route():
    return {"Medtrack congo is running enough"}
