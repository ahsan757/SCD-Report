from fastapi import FastAPI

app = FastAPI(
    title="SCD Continuous Integration Demo",
    description="A small API used to demonstrate an automated CI pipeline.",
    version="1.0.0",
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Continuous Integration demo is running"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}
