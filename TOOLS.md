Developer Tool Exploration

Project

TaskTrack

Tool 1: Ruff — Code Quality

## Category: Code Quality / Linting

Purpose: Ruff checks Python code for common errors, duplicate definitions, unused imports, and style problems.

## Installation:

python -m pip install ruff

## Configuration:
Ruff is configured in pyproject.toml. The project uses a line length of 88 characters and enables selected error and style checks.

How it was used:

python -m ruff check .

Improvement made:
Ruff identified duplicate test function definitions in test_tasktrack.py. The duplicate definitions were removed, leaving one copy of each test.

## Verification:
Ruff was run again and reported: All checks passed!

Tool 2: pytest-cov — Testing and Coverage

Category: Testing

Purpose: pytest-cov measures how much of the Python project is executed by the automated tests.

Installation:

python -m pip install pytest pytest-cov

How it was used:

python -m pytest -v --cov=tasktrack --cov-report=term-missing

## Improvement made:
A test file, test_tasktrack.py, was created and expanded to test TaskTrack functions and main program behavior. Additional tests cover adding and removing tasks, displaying the menu, and exiting the program.

Verification:
The final test run completed with 14 passing tests and 94% code coverage.

## Summary

Ruff improved code quality by identifying duplicate test definitions. pytest-cov helped measure test coverage and identify code that still needs testing. Both tools were successfully run on the TaskTrack project.

