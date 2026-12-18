"""Tests for the return workflow."""

import pytest

from app.returns import process_return, _returns


def test_process_return_success():
    """A valid order id should return a status dict and be stored."""
    _returns.clear()
    result = process_return(42)
    assert result["order_id"] == 42
    assert result["status"] == "processed"
    assert "returned_at" in result
    assert len(_returns) == 1
    assert _returns[0] == result


def test_process_return_invalid_id():
    """Non‑positive or non‑int order ids raise ValueError."""
    with pytest.raises(ValueError):
        process_return(-1)
    with pytest.raises(ValueError):
        process_return("abc")
