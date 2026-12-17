import pytest
from app.returns import calculate_return

def test_calculate_return_basic():
    assert calculate_return(100, 0.1) == 10

def test_calculate_return_zero():
    assert calculate_return(0, 0.5) == 0

def test_calculate_return_negative_rate():
    assert calculate_return(200, -0.05) == -10

# Edge case: large numbers

def test_calculate_return_large():
    assert calculate_return(1_000_000, 0.25) == 250_000
