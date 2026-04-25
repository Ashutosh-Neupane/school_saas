# Trevo Implementation Method

This file answers the practical question: which implementation style should Trevo prefer from the two source apps?

## What To Keep From `denimnation_ecommerce`

Keep these strengths:

- real commerce feature coverage
- practical storefront API shapes
- order, checkout, payment, fulfilment, and CMS requirements already present
- working evidence of the business scope through tests and docs

Do not keep this weakness:

- one app owning too many business domains
- one settings document owning too many decisions

## What To Keep From `nepal_compliance_reference`

Keep these strengths:

- focused settings DocTypes
- strong use of overrides when native ERPNext documents must change behavior
- clear separation of `api`, `overrides`, `custom_code`, `report`, `workspace`, and `public`
- Nepal-first compliance visibility in desk surfaces

Do not keep this weakness:

- one reference app spanning HR, payroll, accounting, date utilities, and compliance under a single installable unit

## Preferred Trevo Method

Trevo should use:

1. `denimnation_ecommerce` as the business requirement source
2. `nepal_compliance_reference` as the coding-pattern and compliance-organization reference
3. brand-new Trevo implementations for any extracted code that would otherwise risk GPL reuse

## Practical Rule Per Feature

- if the feature is already your original ecommerce logic, adapt and refactor it
- if the feature idea comes from Nepal Compliance, rewrite it in Trevo style without copying implementation
- if the feature affects native ERPNext accounting or invoice behavior, prefer targeted overrides instead of duplicating ERPNext transaction flows
