# Automated QA Test Framework

A Python test framework built with pytest that automatically tests application logic, logs results, and generates timestamped reports.

## Features
- Automated test suite using pytest
- Tests a calculator module with multiple assertions per function
- Handles edge cases — negatives, zero, and divide by zero errors
- Auto-generates a CSV report after every test run
- Custom conftest.py for logging and reporting

## How to run
bash
python3 -m venv venv
source venv/bin/activate
pip3 install pytest
pytest test_calculator.py -v

## Output
- Pass/fail results in terminal with timing
- `test-results.csv` — full log of every test run with timestamps

## Tech
- Python 3
- pytest
- CSV logging
- Inspired by QA work done on Apple's Screen Time team