def status(value: float, threshold: float = 80) -> str:
    """Classify resource usage against a warning threshold."""
    return 'warning' if value >= threshold else 'normal'
