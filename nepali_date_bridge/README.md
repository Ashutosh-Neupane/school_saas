# Nepali Date Bridge

`nepali_date_bridge` is a small Frappe app that adds reliable Nepali date conversion and a desk form demo.

It combines:

- backend conversion through the Python `nepali` package
- desk datepicker UX inspired by `rbnkoirala/nepalidate`

## What It Provides

- whitelisted AD <-> BS conversion APIs
- a reusable desk helper for linking Nepali date fields to Frappe `Date` and `Datetime` fields
- a `Nepali Date Demo` single DocType and `Nepali Date Demo Child` table for testing the flow

## Dependency

This app expects the Python package:

```python
from nepali.date_converter import converter
```

Add it to your bench environment before installing the app.

## Bench Install

```bash
bench get-app /path/to/nepali_date_bridge
bench pip install nepali==1.2.0
bench --site your-site install-app nepali_date_bridge
bench --site your-site migrate
```

## Notes

- Nepali date input is stored as AD in the actual Frappe `Date` or `Datetime` field.
- The mirrored BS field is only for desk input/display.
- Vendored picker assets are adapted from `rbnkoirala/nepalidate` and documented in `THIRD_PARTY_NOTICES.md`.
