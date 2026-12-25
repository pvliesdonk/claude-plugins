# parcelweight

Notes for agents working on the parcel weight calculator.

## Commit messages

- Keep the subject line under 60 characters and write it in the imperative mood.
- When a commit changes a courier's divisor, name the courier and the date of its tariff sheet in the body.

## Units

- Lengths are whole centimetres and weights are kilograms; never accept inches or pounds.
- Do not round inside `chargeable_kg`; the caller rounds up to the courier's half kilogram.

## Tariff sheets

- The divisors come from the printed tariff sheets in the dispatch office, not from courier websites.
