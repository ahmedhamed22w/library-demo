import pytest
from app.returns import process_return

def test_process_return_success():
    result = process_return(order_id=123, reason="defective")
    assert result["order_id"] == 123
    assert result["status"] == "processed"
    assert result["reason"] == "defective"

def test_process_return_invalid_order():
    with pytest.raises(ValueError) as exc:
        process_return(order_id=None, reason="wrong size")
    assert "Invalid order_id" in str(exc.value)

# Edge case: empty reason

def test_process_return_empty_reason():
    result = process_return(order_id=456, reason="")
    assert result["reason"] == ""
    assert result["status"] == "processed"
