from pydantic import BaseModel, Field

from lessons.common import MODEL, create_client


class StudyPlan(BaseModel):
    topic: str = Field(description="The study topic")
    steps: list[str] = Field(description="Three short ordered study steps")
    estimated_minutes: int = Field(description="Estimated total study time")


def main() -> None:
    client = create_client()
    response = client.models.generate_content(
        model=MODEL,
        contents="Create a short beginner study plan for learning Python functions.",
        config={"response_mime_type": "application/json", "response_schema": StudyPlan},
    )
    if not response.text:
        raise RuntimeError("The model did not return structured text.")
    plan = StudyPlan.model_validate_json(response.text)
    print(plan.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
