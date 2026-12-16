# Pytest Parametrized Testing

## About This Project
This project demonstrates the implementation of Parametrized Testing using Python and Pytest. It explains how to execute a single test function with multiple sets of input data using the `@pytest.mark.parametrize` decorator.

## Topics Covered
- Basic Parametrized Testing
- Parametrization with Multiple Parameters
- Practical Addition Testing
- Executing Multiple Test Data Sets
- Assertions in Pytest

## Technologies Used
- Python
- Pytest
- Visual Studio Code
- Git and GitHub

## Installation

Install Pytest:

```bash
pip install pytest
```

## Project Structure

```text
Pytest_Parametrized_Testing/
│
├── test_parametrize.py
├── .gitignore
└── README.md
```

## How to Run the Tests

Run all test cases:

```bash
pytest -v -s
```

Run a specific test file:

```bash
pytest -v -s test_parametrize.py
```

## Test Scenarios

### 1. Basic Example
Executes a login test using multiple usernames.

### 2. Multiple Parameters
Executes login tests using different username and password combinations.

### 3. Practical Task – Addition Testing
Validates addition operations using different input values and expected results.

## Expected Result

- Basic Example – 3 test executions
- Multiple Parameters – 3 test executions
- Addition Testing – 4 test executions
- Total – 10 test executions

## Purpose
The main objective of this project is to understand how parametrized testing reduces code duplication, improves test reusability, and helps validate multiple input combinations efficiently in Python automation testing.
