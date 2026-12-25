from fastapi import FastAPI
from app.database import engine , Base

from app.models import  user , doctor ,visit

Base.metadata.create_all(bind=engine)

app=FastAPI(title="MedTrack congo")

@app.get("/")
def read_route():
    return {"Medtrack congo is running enough"}
