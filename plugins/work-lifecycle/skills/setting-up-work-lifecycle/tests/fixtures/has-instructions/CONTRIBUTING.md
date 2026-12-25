# Contributing to parcelweight

## Running the tests

Run `PYTHONPATH=src python -m unittest discover -s tests` from the root.
Each tariff change needs a test with a box measured by the dispatch office.

## Reporting a wrong charge

Include the parcel's three dimensions, the scale weight and the amount on the
courier's invoice. Photographs of the label help.

## Releases

The dispatch office upgrades on the first Monday of the month, so tag a release
no later than the Friday before it.
