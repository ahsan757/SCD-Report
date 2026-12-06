# SCD Report: Continuous Integration for Reliable Software Construction

This repository contains a small FastAPI demonstration application and a GitHub Actions CI workflow for the Software Construction & Development group report.

## Demonstration

The CI workflow runs on pushes to `main` and pull requests targeting `main`. It checks out the code, sets up Python 3.12, installs dependencies, runs Ruff, and executes Pytest.

## Run locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API documentation.

Run checks with:

```bash
ruff check .
pytest -v
```

## Evidence

Collect real GitHub Actions run screenshots and actual test outcomes before including them as evidence in the report. Do not present expected outcomes as measured results.

## Group

- Muhammad Ahsan — 24K-3093
- Fardan Khan — 24K-3111
- Lutfan Haider — 24K-3052
