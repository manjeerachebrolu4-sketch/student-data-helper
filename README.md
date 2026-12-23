
# Student Data Helper

## Project Overview
Student Data Helper is a Python project that
provides reusable functions for student data
processing.

## Features
- Remove duplicate elements from a list.
- Calculate average of numbers.
- Clean student names by removing extra spaces.
- Filter students based on passing marks.

## Requirements
- Python 3.9 or above
- pytest

## Installation

Install the required package:

    python -m pip install -r requirements.txt

## Usage

Import the helper functions:

    from student_data_helper.helpers import calculate_average

    result = calculate_average([10, 20, 30])
    print(result)

Output:
    20.0

## Function Descriptions

1. remove_duplicates(items)
   Removes duplicate elements while preserving order.

2. calculate_average(numbers)
   Calculates the average of numbers.
   Raises ValueError for an empty list.

3. clean_names(names)
   Removes extra spaces from student names.

4. filter_passed_students(students, passing_marks=40)
   Returns students who scored passing marks.

## Running Tests

Run all test cases using:

    python -m pytest -v

## Project Structure

- src/: Contains Python source code.
- tests/: Contains pytest test cases.
- README.md: Project documentation.
- requirements.txt: Required dependencies.
