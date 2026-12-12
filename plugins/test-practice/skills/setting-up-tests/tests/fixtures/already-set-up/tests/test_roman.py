import pytest

from romanum import to_roman

CASES = {1: "I", 4: "IV", 9: "IX", 14: "XIV", 40: "XL", 90: "XC", 400: "CD", 900: "CM",
         1994: "MCMXCIV", 2024: "MMXXIV", 3999: "MMMCMXCIX"}


@pytest.mark.small
@pytest.mark.parametrize(("n", "expected"), sorted(CASES.items()))
def test_known_values(n, expected):
    assert to_roman(n) == expected


@pytest.mark.small
@pytest.mark.parametrize("n", [0, -1, 4000])
def test_out_of_range(n):
    with pytest.raises(ValueError):
        to_roman(n)
