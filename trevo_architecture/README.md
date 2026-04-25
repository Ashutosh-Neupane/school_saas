# trevo_architecture

`trevo_architecture` is a real Frappe app used to manage the decomposition of `denimnation_ecommerce` into the Trevo app suite.

## What This App Does

- stores Trevo app-domain records
- stores source-surface and extraction mapping structure
- stores DocType blueprint records
- exposes manifest and generated inventory APIs
- keeps the architecture work installable and visible inside Frappe

## Why This Exists

The current commerce source app is too broad. This app gives us a controlled place to manage:

- what each future Trevo app owns
- which source files move where
- which settings must be split
- which Nepal compliance patterns are safe to reuse conceptually

## Important Rule

This app can use `nepal_compliance_reference` for pattern study only. It must not copy GPL code or DocType JSON into commercial Trevo apps.
