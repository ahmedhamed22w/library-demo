import pytest

from app.returns import process_return


def test_process_return_basic():
    result = process_return(order_id=123, reason="defective")
    assert isinstance(result, dict)
    assert result["status"] == "processed"
    assert result["order_id"] == 123
    assert result["reason"] == "defective"


def test_process_return_invalid_reason():
    with pytest.raises(ValueError):
        process_return(order_id=456, reason="")


# Additional edge case

def test_process_return_non_integer_order_id():
    result = process_return(order_id="ABC", reason="wrong size")
    assert result["order_id"] == "ABC"
