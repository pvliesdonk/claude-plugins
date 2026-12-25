import unittest

from parcelweight import chargeable_kg


class ChargeableTest(unittest.TestCase):
    def test_bulky_box_is_charged_by_volume(self) -> None:
        self.assertEqual(chargeable_kg(1.0, 50, 40, 30), 12.0)
