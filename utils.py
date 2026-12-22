def add_item(item, items=None):
    """Append item to items. Without a list, start a new one."""
    if items is None:
        items = []
    items.append(item)
    return items


def is_even(number):
    """Return True if the number is even."""
    return number % 2 == 0


def apply_discount(price, discount):
    return price * (1 - discount)


def average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0
