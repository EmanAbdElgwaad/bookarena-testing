# BookArena Testing Project (CSC411)

Term project: testing an open-source system end to end.

- System under test: BookArena (Flask, SQLAlchemy, SQLite), https://github.com/aldrinjenson/flask-library-management
- Team: Eman Elsayed Mohamed AbdElgwaad (320230193), Reem Ahmed Amin (320230199)

## Run everything with one command

    pip install -r requirements.txt
    pip install pytest pytest-cov pytest-bdd flake8 bandit locust
    pytest

Expected result: all tests pass, and the two known defects (DEFECT-02, DEFECT-03) are reported as xfailed.
Tests use a separate database (test_project.db) selected through DATABASE_URL. The real project.db is never touched.

## Changes made to the SUT

1. app/__init__.py: database URI read from DATABASE_URL (so tests use a separate database).
2. app/routes/transaction_routes.py, app/utils.py: new feature, maximum 5 active loans per member (FR-13), plus a "loans left" message, built with TDD, ATDD and BDD.
3. app/templates/transactions/list.html: fix of DEFECT-01.

Every change is a separate commit (see git log).

## Repository map

| Path | Content |
|---|---|
| docs/test_plan.md | Test plan and 10 risks |
| docs/requirements_review.md | Static review of the requirements |
| docs/static_analysis.md, flake8_report.txt, bandit_report.txt | Static analysis |
| docs/test_design.md | EP, BVA, decision table, state transition |
| docs/atdd_cases.md, tests/features/ | ATDD cases and BDD scenarios |
| docs/whitebox_before.txt, whitebox_after.txt | Coverage on two functions |
| docs/test_cases.md, docs/traceability_matrix.md | Test cases and traceability |
| docs/defect_register.md | DEFECT-01 to DEFECT-06 |
| docs/performance_plan.md, performance_results.md, docs/perf/ | Locust experiment |
| .github/workflows/ci.yml | CI pipeline |
| evidence/ | Screenshots |
| tests/ | Automated tests |
| tools/ | Scripts |

## CI

GitHub Actions runs flake8, bandit and pytest on every push. A deliberately failing run is kept on the branch ci-controlled-failure (not merged).

## Team contributions

Reem Ahmed Amin: co-selected the system under test, co-wrote the SUT documentation (proposal), and supported the early planning. The testing work in this repository was carried out by Eman.
## System version
BookArena (aldrinjenson/flask-library-management), branch main, downloaded 3 December 2026, Python 3.12. Baseline commit before any change: 32c7ba5.

## CI note
Static analysis (flake8, bandit) runs on every push but is informational (does not stop the pipeline), because the original code has 19 known style warnings. The test stage stops the pipeline on failure.
