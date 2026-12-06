"""Small FastAPI application used to demonstrate continuous integration."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="CI Demonstration API",
    description="A small API used to demonstrate automated testing and CI.",
    version="1.0.0",
)


class GreetingRequest(BaseModel):
    """Input model for the greeting endpoint."""

    name: str = Field(min_length=1, max_length=50)


@app.get("/")
def read_root() -> dict[str, str]:
    """Return basic API information."""
    return {"message": "CI Demonstration API", "status": "running"}


@app.get("/health")
def health_check() -> dict[str, str]:
    """Expose a health-check endpoint for automated verification."""
    return {"status": "healthy"}


@app.post("/greet")
def greet(request: GreetingRequest) -> dict[str, str]:
    """Return a greeting for the supplied name."""
    return {"message": f"Hello, {request.name}!"}
