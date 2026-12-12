from decimal import Decimal

from ledger import post


def test_first_posting_opens_the_account():
    assert post("cash", Decimal("10.00")) == Decimal("10.00")


def test_second_posting_adds_to_the_balance():
    # Relies on the posting above having run first.
    assert post("cash", Decimal("5.00")) == Decimal("15.00")
