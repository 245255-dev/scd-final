RATES: dict[str, int] = {"standard": 100, "priority": 150, "express": 200}


def calculate_fee(kind: str, quantity: int) -> int:
    """Return the fee in rupees for `quantity` parcels of delivery type `kind`."""
    if kind not in RATES:
        raise ValueError(f"Unknown delivery type: {kind}")
    if quantity < 1:
        raise ValueError("Quantity must be at least 1")
    return RATES[kind] * quantity