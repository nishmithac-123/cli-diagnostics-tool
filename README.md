# CLI Diagnostics Tool

## 1. Project Introduction

CLI Diagnostics Tool is a Python-based command-line application
that checks the health of a developer's computer environment.

It generates human-readable and JSON diagnostic reports.

## 2. Features

- Checks Python version.
- Checks available disk space.
- Checks environment variables.
- Checks installed developer tools.
- Generates TXT reports.
- Generates JSON reports.
- Supports automated testing.

## 3. Requirements

- Python 3.10 or above
- pip
- pytest

## 4. Installation

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install the project:

python -m pip install -e .

## 5. Usage

Run the diagnostic tool:

cli-diagnostics

Generate a text report:

cli-diagnostics --format text --output reports/sample_report.txt

Generate a JSON report:

cli-diagnostics --format json --output reports/sample_report.json

## 6. Run Tests

Install pytest:

python -m pip install pytest

Run all tests:

python -m pytest

## 7. Project Structure

```text
cli_diagnostics_tool/
│
├── reports/
│   ├── sample_report.txt
│   └── sample_report.json
│
├── samples/
│   └── diagnostic-events.json
│
├── src/
│   └── cli_diagnostics/
│       ├── __init__.py
│       ├── diagnostics.py
│       └── main.py
│
├── tests/
│   ├── test_success.py
│   ├── test_missing_dependency.py
│   └── test_invalid_config.py
│
├── .gitignore
├── pyproject.toml
└── README.md
```

## 8. Expected Outcome

The application checks the developer environment and
generates diagnostic reports in TXT and JSON formats.