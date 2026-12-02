import pytest
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status

def test_calculate_average_normal():
    grades = [85, 90, 78, 92]
    assert calculate_average(grades) == 88.75

def test_calculate_average_empty():
    assert calculate_average([]) == 0

def test_calculate_average_single_grade():
    assert calculate_average([100]) == 100

def test_get_highest_grade_normal():
    grades = [85, 90, 78, 92]
    assert get_highest_grade(grades) == 92

def test_get_highest_grade_empty():
    assert get_highest_grade([]) == 0

def test_get_highest_grade_single_grade():
    assert get_highest_grade([100]) == 100

def test_is_valid_grade_normal():
    assert is_valid_grade(85) == True
    assert is_valid_grade(100) == True
    assert is_valid_grade(0) == True

def test_is_valid_grade_invalid():
    assert is_valid_grade(-5) == False
    assert is_valid_grade(101) == False
    assert is_valid_grade(85.5) == False
    assert is_valid_grade('85') == False
    assert is_valid_grade(True) == False

def test_get_status_passed():
    assert get_status(85) == 'Passed'
    assert get_status(90) == 'Passed'
    assert get_status(60) == 'Passed'

def test_get_status_failed():
    assert get_status(59) == 'Failed'
    assert get_status(45) == 'Failed'
    assert get_status(0) == 'Failed'
