"""Pure expense rules, independent of the command-line interface."""
from decimal import Decimal, InvalidOperation


def make_expense(amount_text, description):
    """Validate input and return a canonical, JSON-safe expense record."""
    try:
        amount = Decimal(amount_text)
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("amount must be a valid decimal number")
    if not amount.is_finite() or amount <= 0:
        raise ValueError("amount must be greater than zero")
    if amount.as_tuple().exponent < -2:
        raise ValueError("amount may have at most two decimal places")
    clean_description = description.strip()
    if not clean_description:
        raise ValueError("description must not be empty")
    return {"amount": format(amount, ".2f"), "description": clean_description}


def total_expenses(expenses):
    """Sum expense amounts exactly to cents."""
    return sum((Decimal(str(item["amount"])) for item in expenses), Decimal("0.00"))
