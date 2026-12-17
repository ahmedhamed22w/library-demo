"""Return workflow module.

This module provides a simple function to calculate the return amount
based on a principal and a return rate.
"""

def calculate_return(principal: float, rate: float) -> float:
    """Return the monetary return for a given principal and rate.

    Parameters
    ----------
    principal: float
        The initial amount of money.
    rate: float
        The return rate expressed as a decimal (e.g., 0.1 for 10%).

    Returns
    -------
    float
        The calculated return amount.
    """
    return principal * rate
