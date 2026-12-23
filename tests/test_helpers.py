
import pytest

from student_data_helper.helpers import (
    remove_duplicates,
    calculate_average,
    clean_names,
    filter_passed_students
)


# Test 1: Remove duplicates
def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]


# Test 2: Empty list
def test_remove_duplicates_empty():
    assert remove_duplicates([]) == []


# Test 3: Calculate average
def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20


# Test 4: Handle empty list
def test_calculate_average_empty():
    with pytest.raises(ValueError):
        calculate_average([])


# Test 5: Clean student names
def test_clean_names():
    assert clean_names([" Ram ", " Sita "]) == ["Ram", "Sita"]


# Test 6: Empty names
def test_clean_names_empty():
    assert clean_names([]) == []


# Test 7: Filter passed students
def test_filter_passed_students():
    students = {
        "Ram": 80,
        "Sita": 30,
        "John": 60
    }

    assert filter_passed_students(students) == {
        "Ram": 80,
        "John": 60
    }


# Test 8: Nobody passed
def test_filter_no_students_passed():
    students = {"Ram": 20, "Sita": 30}

    assert filter_passed_students(students) == {}
