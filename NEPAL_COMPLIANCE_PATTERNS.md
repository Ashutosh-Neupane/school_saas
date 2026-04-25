# Nepal Compliance Pattern Notes

This file records what we can safely learn from `yarsa/nepal-compliance` without copying GPL code.

## What We Studied

- product coverage
- app layout
- report-heavy compliance design
- setup and post-install hooks
- Nepal-first naming and discoverability

## Patterns Worth Reusing As Ideas

### 1. Make Nepal compliance explicit

Do not hide Nepal-specific logic inside generic names. Use names like:
- `*_compliance_nepal`
- `*_payments_nepal`
- `*_accounting_nepal`

This makes legal scope, release scope, and dependency scope visible.

### 2. Put compliance in first-class desk surfaces

Compliance should not feel like random helper code. It should have:
- focused settings
- logs
- reports
- setup checklist
- visible status

### 3. Use setup hooks for repeatable bootstrap

The reference app shows the value of making setup reproducible. Trevo should keep that idea, but split it per app:
- payment app seeds gateway records
- compliance app seeds fiscal defaults
- whitelabel app seeds branding defaults
- ops app seeds workspace/report shortcuts

### 4. Separate reporting from helpers

Reports should live with the domain they explain:
- payment settlement reports in payments
- CBMS status reports in compliance
- pick/fulfilment reports in ops

### 5. Keep audit trails near the domain

If a feature changes regulated or financial state, keep:
- its log DocType
- its failure state
- its retry flow
- its support documentation

in the same app.

## Patterns We Should Avoid Repeating

### 1. One app owning too many business areas

Trevo should not combine:
- ecommerce
- HR
- payroll
- accounting
- date utilities
- compliance dashboards

inside one installable unit.

### 2. One settings DocType controlling unrelated domains

`Ecommerce Settings` in the current app is already a warning sign. Trevo should replace it with focused settings such as:
- `Trevo Commerce Core Settings`
- `Trevo Payment Nepal Settings`
- `Trevo Commerce Compliance Settings`
- `Trevo Commerce Ops Settings`
- `Trevo Whitelabel Settings`

### 3. Reusing GPL implementation details

Safe:
- feature ideas
- architecture ideas
- compliance checklists
- release discipline

Unsafe without GPL consequences:
- copied Python code
- copied DocType JSON
- copied SQL or report definitions
- copied templates

## Practical Trevo Coding Rules

1. No app should own more than one primary business capability.
2. No settings DocType should mix storefront, payments, compliance, and branding fields.
3. Public APIs should be grouped by domain and documented with side effects.
4. Financial and compliance state changes must always have logs.
5. Reports belong in the app that owns the underlying operational truth.
6. Shared utilities should stay tiny and dependency-light.
