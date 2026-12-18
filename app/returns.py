"""Return workflow module.

This module provides a simple return processing function used in the
library demo.  The implementation is intentionally minimal – it simply
records the return and returns a status dictionary.
"""

from datetime import datetime

# In a real application this would interact with a database.  For the
# purposes of the demo we keep an in‑memory list.
_returns = []


def process_return(order_id: int) -> dict:
    """Process a return for the given *order_id*.

    Parameters
    ----------
    order_id: int
        Identifier of the order being returned.

    Returns
    -------
    dict
        A dictionary containing the order id, the timestamp of the
        return and a status flag.
    """
    if not isinstance(order_id, int) or order_id <= 0:
        raise ValueError("order_id must be a positive integer")
    record = {
        "order_id": order_id,
        "returned_at": datetime.utcnow().isoformat() + "Z",
        "status": "processed",
    }
    _returns.append(record)
    return record

# Expose the internal list for testing purposes.
__all__ = ["process_return", "_returns"]
