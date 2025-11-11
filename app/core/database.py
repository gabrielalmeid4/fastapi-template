from sqlalchemy import create_engine
from sqlmodel import Session, SQLModel
from dotenv import load_dotenv
import os
from typing import Annotated
from fastapi import Depends

from app.domain.models.example import Example

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

connect_args = {"check_same_thread": False}
engine = create_engine(DATABASE_URL, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDependency = Annotated[Session, Depends(get_session)]