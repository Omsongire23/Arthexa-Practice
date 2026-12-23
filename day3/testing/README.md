# Day 3 - Unit Testing and Debugging

## Objective

Implement automated unit testing for the Python bill
splitter using Pytest and understand regression testing.

## Technologies Used

- Python 3.13
- Pytest 9.2.0
- Ubuntu Linux
- Git and GitHub

## Test Cases

| Test Case | Expected Result |
|-----------|----------------|
| Normal bill | Correct total |
| Zero tip | Original bill amount |
| One person | Full bill with tip |
| Multiple people | Equal distribution |
| Zero people | ValueError |
| Negative bill | ValueError |
| Negative tip | ValueError |
| Tip above 100% | ValueError |
| Invalid text input | ValueError |
| Fractional people | ValueError |

## Debugging Exercise

An intentional logical error was introduced by changing
the tip calculation divisor from 100 to 10.

- Initial results: 10 passed
- After introducing bug: 3 failed, 7 passed
- After fixing bug: 10 passed

## Challenges Faced

A syntax error occurred when test code and implementation
code were accidentally combined in the same file.

## Solution

Restored the original implementation from the Day 2
Git branch and verified the syntax using py_compile.

## How to Run

    python -m pip install pytest
    python -m pytest -v

## Key Learnings

- Unit testing
- Exception testing
- Boundary conditions
- Debugging
- Regression testing
- Git file recovery
