# Simulated CI Demonstration (Not Actual GitHub Actions Evidence)

> **IMPORTANT:** Every log and outcome in this document is illustrative and simulated.
> These are not screenshots, logs, or results produced by a real GitHub Actions run.
> Use this file to explain the expected CI behaviour in the report, not as experimental
> evidence. Replace it with genuine run details after executing the workflow.

## Scenario A — Simulated successful pipeline

**Illustrative trigger:** push to `main`  
**Illustrative commit:** `demo-success-001`  
**Illustrative conclusion:** SUCCESS (simulated only)

```text
[SIMULATED] GitHub Actions workflow: Continuous Integration
[SIMULATED] Job: Code quality and automated tests
[SIMULATED] Step 1: Check out source code ............... PASSED
[SIMULATED] Step 2: Set up Python 3.12 .................. PASSED
[SIMULATED] Step 3: Install dependencies ............... PASSED
[SIMULATED] Step 4: Ruff code-quality check ............ PASSED
[SIMULATED] Step 5: pytest ............................. PASSED

[SIMULATED] pytest summary: 4 passed
[SIMULATED] Overall workflow conclusion: SUCCESS
```

**Interpretation:** In a real run, a successful result means the configured Ruff check and
automated tests completed without reporting errors for the commit. It does not prove the
software is free from all defects; it only demonstrates that the configured checks passed.

## Scenario B — Simulated failing pipeline

**Illustrative trigger:** push to a feature branch  
**Illustrative cause:** a deliberately incorrect expected value in a test  
**Illustrative conclusion:** FAILURE (simulated only)

```text
[SIMULATED] GitHub Actions workflow: Continuous Integration
[SIMULATED] Step 1: Check out source code ............... PASSED
[SIMULATED] Step 2: Set up Python 3.12 .................. PASSED
[SIMULATED] Step 3: Install dependencies ............... PASSED
[SIMULATED] Step 4: Ruff code-quality check ............ PASSED
[SIMULATED] Step 5: pytest ............................. FAILED

[SIMULATED] Example assertion:
Expected: {"status": "ready"}
Actual:   {"status": "healthy"}

[SIMULATED] pytest summary: 1 failed, 3 passed
[SIMULATED] Overall workflow conclusion: FAILURE
```

**Interpretation:** The test failure prevents the workflow from being marked successful.
The failure points developers to a mismatch between the test's expected behaviour and the
application's actual response.

## Scenario C — Simulated correction

The developer checks whether the application behaviour or the test expectation is wrong.
After confirming the intended API contract, the developer corrects the incorrect test
expectation and pushes the change. The pipeline is then triggered again.

```text
[SIMULATED] Corrected test expectation to match the documented API response
[SIMULATED] Ruff code-quality check .................... PASSED
[SIMULATED] pytest ..................................... PASSED
[SIMULATED] pytest summary: 4 passed
[SIMULATED] Overall workflow conclusion: SUCCESS
```

## What the group must collect for actual experimental evidence

1. Open the repository's **Actions** tab and run the workflow by pushing a commit or
   using the manual `workflow_dispatch` trigger.
2. Save the real workflow run URL, commit SHA, date, and conclusion.
3. Capture the actual job summary and test output.
4. For a genuine failure demonstration, use a temporary branch and a deliberately
   failing test, record the failed run, then fix the test and record the next run.
5. Replace these simulated examples in the final report with the observed results.
   Never describe simulated outputs as measured experimental results.

## Suggested report wording

"The following scenarios are simulated to illustrate the expected behaviour of the CI
pipeline. They are included as explanatory examples and are not claimed as actual
workflow executions. Experimental observations will be reported separately after
running the workflow on GitHub Actions."
