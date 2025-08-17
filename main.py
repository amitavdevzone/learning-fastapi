from fastapi import FastAPI
from sqlmodel import SQLModel, Field, create_engine, Session
from typing import Dict, List, Optional
from dotenv import load_dotenv
import os

from models import User

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "")
engine = create_engine(DATABASE_URL, echo=True)


SQLModel.metadata.create_all(engine)
session = Session(engine)

app = FastAPI()


@app.get("/")
def read_root() -> List[User]:
    return session.query(User).all()


@app.post("/users")
def create_user(user: User) -> User:
    session.add(user)
    session.commit()
    session.refresh(user)
    return user
