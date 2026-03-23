from fastapi import FastAPI
from models.db import db
from models.models import Sheep

app = FastAPI()

@app.get("/sheep/", response_model=list[Sheep])
def read_all_sheep():
    return list(db.data.values())

@app.post("/sheep/", status_code=201, response_model=Sheep)
def add_sheep(sheep: Sheep):
    db.data[sheep.id] = sheep
    return sheep
