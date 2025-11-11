from fastapi import APIRouter, Depends
from app.domain.services.example_service import ExampleService
from app.domain.models.example import Example
from app.domain.schemas.example import ExampleCreate

router = APIRouter()


@router.get("/hello-world")
def hello_world():
    return {"message": "Hello, World!"}


@router.get("/examples")
def get_examples(example_service: ExampleService = Depends()) -> list[Example]:
    return example_service.get_examples()


@router.post("/examples")
def create_example(
    example: ExampleCreate, example_service: ExampleService = Depends()
) -> Example:
    return example_service.create_example(example)


@router.get("/examples/{example_id}")
def get_example(
    example_id: int, example_service: ExampleService = Depends()
) -> Example:
    return example_service.get_example(example_id)


@router.put("/examples/{example_id}")
def update_example(
    example_id: int, example: Example, example_service: ExampleService = Depends()
) -> Example:
    return example_service.update_example(example_id, example)


@router.delete("/examples/{example_id}")
def delete_example(
    example_id: int, example_service: ExampleService = Depends()
) -> dict:
    example_service.delete_example(example_id)
    return {"message": "Example deleted successfully"}
