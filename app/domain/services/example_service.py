from app.domain.models.example import Example
from app.core.database import SessionDependency
from app.domain.schemas.example import ExampleCreate
from sqlmodel import select
from fastapi.exceptions import HTTPException


class ExampleService:
    def __init__(self, session: SessionDependency):
        self.session = session

    def create_example(self, example: ExampleCreate) -> Example:
        example = Example(name=example.name)
        self.session.add(example)
        self.session.commit()
        self.session.refresh(example)
        return example

    def get_examples(self) -> list[Example]:
        examples = self.session.exec(select(Example)).all()
        return examples

    def get_example(self, example_id: int) -> Example:
        example = self.session.get(Example, example_id)
        if not example:
            raise HTTPException(status_code=404, detail="Example not found")
        return example

    def update_example(self, example_id: int, example: Example) -> Example:
        db_example = self.session.get(Example, example_id)
        if not db_example:
            raise HTTPException(status_code=404, detail="Example not found")
        db_example.name = example.name
        self.session.add(db_example)
        self.session.commit()
        self.session.refresh(db_example)
        return db_example

    def delete_example(self, example_id: int):
        example = self.session.get(Example, example_id)
        if not example:
            raise HTTPException(status_code=404, detail="Example not found")
        self.session.delete(example)
        self.session.commit()
