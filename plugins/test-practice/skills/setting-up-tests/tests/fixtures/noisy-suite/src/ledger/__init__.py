"""A tiny double-entry ledger."""

from __future__ import annotations

import warnings
from decimal import Decimal

_registry: dict[str, Decimal] = {}


def amount(text: str) -> Decimal:
    """Parse an amount; the float path is deprecated."""
    if "." not in text:
        warnings.warn("integer amounts are deprecated; write 10.00", DeprecationWarning, stacklevel=2)
    return Decimal(text)


def post(account: str, value: Decimal) -> Decimal:
    """Add *value* to *account* in the process-wide registry and return the balance."""
    _registry[account] = _registry.get(account, Decimal(0)) + value
    return _registry[account]
