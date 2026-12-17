"""Return workflow module.

This module provides a simple function to process a return request.
"""

from typing import Any, Dict


def process_return(order_id: Any, reason: str) -> Dict[str, Any]:
    """Process a return request.

    Parameters
    ----------
    order_id : Any
        Identifier of the order to return. Can be any hashable type.
    reason : str
        Reason for the return. Must be a non-empty string.

    Returns
    -------
    dict
        Dictionary containing the status, order_id, and reason.

    Raises
    ------
    ValueError
        If ``reason`` is empty.
    """
    if not reason:
        raise ValueError("reason must be a non-empty string")
    return {"status": "processed", "order_id": order_id, "reason": reason}
