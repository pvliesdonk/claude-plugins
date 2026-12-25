"""Format tea steeping times."""


def label(seconds: int) -> str:
    """Give a steeping time as minutes and seconds, such as ``2:30``."""
    minutes, rest = divmod(seconds, 60)
    return f"{minutes}:{rest:02d}"
