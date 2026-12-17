def process_return(order_id, reason):
    """Process a return for a given order.

    Parameters
    ----------
    order_id : int
        Identifier of the order to return.
    reason : str
        Reason for the return.

    Returns
    -------
    dict
        Dictionary containing the order_id, status and reason.

    Raises
    ------
    ValueError
        If order_id is falsy.
    """
    if not order_id:
        raise ValueError("Invalid order_id")
    # In a real system, more logic would be here.
    return {"order_id": order_id, "status": "processed", "reason": reason}
