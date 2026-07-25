from fastapi import FastAPI, Depends, HTTPException
import os
from . import crud
from sqlalchemy.orm import Session
from sqlalchemy import text
from .database import Base, engine, get_db

app = FastAPI()

@app.get("/")
def home():
    host = os.getenv ("DB_HOST", "Nao encontrei")
    user = os.getenv ("DB_USER", "-")
    database = os.getenv ("DB_NAME", "-")
    return {
        "Host": host,
        "User": user, 
        "Database": database
    }

@app.get("/health")
def health(db: Session = Depends (get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"Database funcionando, patrao!"}
    except Exception as e:
        return {f"Deu ruim: {e}"}

@app.get("/produtos")
def list_products(db: Session = Depends(get_db)):
        return crud.list_products(db)