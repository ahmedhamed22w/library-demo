# app/returns.py
# Simple return workflow implementation
# Maintains in-memory order and processed return records

# In a real system these would be database tables
_orders = {
    1: {"id": 1, "status": "shipped", "items": ["widget", "gadget"]},
    2: {"id": 2, "status": "delivered", "items": ["thingamajig"]},
}

_processed_returns = []


def request_return(order_id, items):
    """Create a return request for the given order.

    Parameters
    ----------
    order_id : int
        Identifier of the order to return.
    items : list[str]
        List of item names to return.

    Returns
    -------
    dict
        Return record containing ``order_id``, ``items`` and a ``status``.

    Raises
    ------
    ValueError
        If the order does not exist, is not in a returnable state, or
        the items list is empty.
    """
    if order_id not in _orders:
        raise ValueError(f"Order {order_id} does not exist")
    order = _orders[order_id]
    if order["status"] not in {"shipped", "delivered"}:
        raise ValueError(f"Order {order_id} is not returnable (status={order['status']})")
    if not items:
        raise ValueError("Return items list cannot be empty")
    # Simple validation: items must be part of the order
    if not set(items).issubset(set(order["items"])):
        raise ValueError("Return items must be part of the original order")
    record = {"order_id": order_id, "items": items, "status": "pending"}
    _processed_returns.append(record)
    return record


def get_return_records():
    """Return a copy of all processed return records."""
    return list(_processed_returns)

# Expose the internal structures for testing purposes
__all__ = ["_orders", "_processed_returns", "request_return", "get_return_records"]
