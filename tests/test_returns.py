# tests/test_returns.py
import pytest
from app.returns import request_return, _orders, _processed_returns

# Test valid return request

def test_valid_return():
    record = request_return(1, ["widget"])
    assert record["order_id"] == 1
    assert record["items"] == ["widget"]
    assert record["status"] == "pending"
    assert record in _processed_returns

# Test return of non-existent order

def test_invalid_order():
    with pytest.raises(ValueError) as exc:
        request_return(999, ["widget"])
    assert "does not exist" in str(exc.value)

# Test return of order in non-returnable state

def test_non_returnable_status():
    # Add an order that is cancelled
    _orders[3] = {"id": 3, "status": "cancelled", "items": ["foo"]}
    with pytest.raises(ValueError) as exc:
        request_return(3, ["foo"])
    assert "not returnable" in str(exc.value)

# Test empty items list

def test_empty_items():
    with pytest.raises(ValueError) as exc:
        request_return(1, [])
    assert "cannot be empty" in str(exc.value)

# Test items not part of order

def test_invalid_items():
    with pytest.raises(ValueError) as exc:
        request_return(1, ["nonexistent"])
    assert "must be part of the original order" in str(exc.value)

# Edge case: duplicate return request

def test_duplicate_return():
    # First request
    record1 = request_return(2, ["thingamajig"])
    # Second request for same item
    record2 = request_return(2, ["thingamajig"])
    assert record1 is not record2
    assert record1 in _processed_returns
    assert record2 in _processed_returns
