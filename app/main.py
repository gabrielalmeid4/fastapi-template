
from fastapi import FastAPI
from app.api.v1.examples import router as example_router
from app.core.database import create_db_and_tables
from app.domain.models.example import Example

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(example_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"Hello": "World"}