"""Small, explicit unit helpers.

Every project built from this template keeps unit conversions in one place, so a
reviewer can check them once instead of hunting through notebooks.
"""

MINUTES_PER_HOUR = 60


def energy_mwh(power_mw: float, interval_minutes: int) -> float:
    """Energy in MWh delivered by a constant `power_mw` over one interval.

    >>> energy_mwh(12.0, 5)
    1.0
    """
    if interval_minutes <= 0:
        raise ValueError("interval_minutes must be positive")
    return power_mw * interval_minutes / MINUTES_PER_HOUR
