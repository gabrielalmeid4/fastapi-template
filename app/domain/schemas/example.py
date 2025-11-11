from pydantic import BaseModel


class ExampleCreate(BaseModel):
    name: str
