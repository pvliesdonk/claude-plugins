import pytest

from ledger import amount


@pytest.mark.parametrize("n", range(150))
def test_decimal_amounts(n):
    assert amount(f"{n}.00") == n


@pytest.mark.parametrize("n", range(100))
def test_integer_amounts_still_parse(n):
    assert amount(str(n)) == n
