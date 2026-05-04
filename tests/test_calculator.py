import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

def test_simple_interest():
    assert calculate_simple_interest(10000, 7, 3) == 2100.0
    assert calculate_simple_interest(1500, 3.5, 1) == 52.5
    assert calculate_simple_interest(0, 10, 5) == 0.0
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 5, 2)

def test_compound_interest():
    assert round(calculate_compound_interest(5000, 4, 2, 1), 2) == 5408.0
    assert round(calculate_compound_interest(2000, 6, 1, 4), 2) == 2122.73
    assert calculate_compound_interest(0, 10, 1) == 0.0
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=0)

def test_tax():
    assert calculate_tax(80000, 15) == 12000.0
    assert calculate_tax(1250, 20) == 250.0
    assert calculate_tax(5000, 0) == 0.0
    with pytest.raises(ValueError):
        calculate_tax(1000, 140)