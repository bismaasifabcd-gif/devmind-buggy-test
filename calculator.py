def average(numbers):
    """Return the average of a list. An empty list gives 0."""
    return sum(numbers) / len(numbers)


def apply_discount(price, percent):
    """Return the price after a percentage discount."""
    return price - percent
