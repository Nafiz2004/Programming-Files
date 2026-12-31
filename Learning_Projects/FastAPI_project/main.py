
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI is working!"}

@app.get("/info")
def info():
    return {
            "Name" : "Nafiz",
            "Uni"  : "HSTU",
            }

@app.get("/customer_id")
def get_id(customer_id:int, name:str):
    return {
        "customer_id": customer_id,
        "name": name,
        "status": "Active"
        }
