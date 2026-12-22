def average(numbers):
    """Return the average of a list. An empty list gives 0."""
    return sum(numbers) / len(numbers) if numbers else 0


def apply_discount(price, percent):
    """Return the price after a percentage discount."""
    return price * (1 - percent / 100)
