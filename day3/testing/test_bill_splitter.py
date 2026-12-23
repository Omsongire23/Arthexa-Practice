import pytest
from bill_splitter import total_with_tip, share_per_person


# Test 1: Normal bill with tip
def test_normal_bill():
    assert total_with_tip(1000, 10) == pytest.approx(1100)


# Test 2: Zero tip
def test_zero_tip():
    assert total_with_tip(1000, 0) == pytest.approx(1000)


# Test 3: One person
def test_one_person():
    assert share_per_person(500, 10, 1) == pytest.approx(550)


# Test 4: Multiple people
def test_multiple_people():
    assert share_per_person(1000, 20, 4) == pytest.approx(300)


# Test 5: Zero people
def test_zero_people():
    with pytest.raises(ValueError):
        share_per_person(1000, 10, 0)


# Test 6: Negative bill
def test_negative_bill():
    with pytest.raises(ValueError):
        total_with_tip(-500, 10)


# Test 7: Negative tip
def test_negative_tip():
    with pytest.raises(ValueError):
        total_with_tip(1000, -10)


# Test 8: Tip above 100 percent
def test_excessive_tip():
    with pytest.raises(ValueError):
        total_with_tip(1000, 150)


# Test 9: Invalid text input
def test_invalid_input():
    with pytest.raises(ValueError):
        total_with_tip("abc", 10)


# Test 10: Fractional number of people
def test_fractional_people():
    with pytest.raises(ValueError):
        share_per_person(1000, 10, 2.5)
