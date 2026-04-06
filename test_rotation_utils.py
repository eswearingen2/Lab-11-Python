"""
Program: test_rotation_utils.py
Author: Ethan Swearingen
Purpose: Unit tests for the adjust_rotation function using pytest.
Starter Code: Logic based on rotation_utils.py .
Date: 04/05/2026
"""
import pytest
from rotation_utils import adjust_rotation

def test_positive_within_range():
    # Input: 100 -> Expected Output: 100
    assert adjust_rotation(100) == 100

def test_positive_one_rotation():
    # Input: 460 -> Expected Output: 100
    assert adjust_rotation(460) == 100

def test_positive_multiple_rotations():
    # Input: 820 -> Expected Output: 100
    assert adjust_rotation(820) == 100

def test_negative_within_one_rotation():
    # Input: -100 -> Expected Output: 260
    assert adjust_rotation(-100) == 260

def test_negative_more_than_one_rotation():
    # Input: -460 -> Expected Output: 260
    assert adjust_rotation(-460) == 260

def test_negative_multiple_rotations():
    # Input: -820 -> Expected Output: 260
    assert adjust_rotation(-820) == 260

def test_non_numeric_input():
    # Verifies that a TypeError is raised for string input
    with pytest.raises(TypeError):
        adjust_rotation("abc")