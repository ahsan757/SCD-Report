# Continuous Integration for Reliable Software Construction

**Course:** Software Construction & Development  
**Topic:** Continuous Integration for Reliable Software Construction

## Group members
- Muhammad Ahsan — 24K-3093
- Fardan Khan — 24K-3111
- Lutfan Haider — 24K-3052

## Project objective
This repository contains a small FastAPI application and an automated GitHub Actions pipeline. The practical demonstration shows how pushes to `main` and pull requests targeting `main` trigger repeatable code-quality checks and automated tests.

## Technology stack
- Python 3.12
- FastAPI
- pytest and HTTPX
- Ruff
- GitHub Actions

## CI pipeline
1. GitHub receives a push to `main` or a pull request targeting `main`.
2. GitHub Actions checks out the source code.
3. The workflow sets up Python and installs dependencies.
4. Ruff checks code quality.
5. pytest executes the automated test suite.
6. A failed check marks the workflow run as failed; a successful run validates that commit against the configured checks.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install -r requirements.txt
ruff check .
pytest -v
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

## Evidence for the report
After the workflow runs, record the actual run URL, commit, date, conclusion, and test output. Capture screenshots from the Actions run summary and job steps. To demonstrate failure handling, introduce a temporary controlled failing test on a separate branch, observe the failed run, then correct it and record the successful run. Do not report results until observed.

## Repository structure
```text
.
├── .github/workflows/ci.yml
├── app/main.py
├── tests/test_main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Academic integrity
The group should verify the implementation, run the pipeline, interpret observed results, and write its own analysis. Disclose AI assistance according to the assignment guidelines.
