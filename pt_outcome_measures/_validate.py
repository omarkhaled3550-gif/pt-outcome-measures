def check_items(items, count, low, high, name):
    """Make sure a list of item scores has the right length and range."""
    if len(items) != count:
        raise ValueError(f"{name} needs {count} items, got {len(items)}")
    for i, value in enumerate(items, start=1):
        if value is None:
            continue
        if not isinstance(value, int) or not low <= value <= high:
            raise ValueError(f"{name} item {i} must be a whole number from {low} to {high}, got {value!r}")
