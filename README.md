# School SaaS Workspace

This workspace is now centered on one practical goal: turn the current `denimnation_ecommerce` app into a clean Trevo Cloud Nepal-compliant commerce platform without repeating the "one giant app" problem.

## What We Are Keeping Active

- `denimnation_ecommerce`: the current source app and feature inventory
- `nepali_date_bridge`: the shared Nepal date utility foundation
- `Dockerfile`
- `docker-compose.enhanced.yml`

## What This Repository Now Contains

- the current ecommerce implementation in `denimnation_ecommerce`
- the Nepal date bridge in `nepali_date_bridge`
- workspace-level architecture and documentation standards
- a Trevo multi-app blueprint under `trevo_architecture/`
- real installable Trevo apps under `trevo_architecture/apps/`
- validation tests that make sure the blueprint stays complete

## Architecture Direction

The target is a smaller-app Trevo suite instead of one all-purpose app:

1. `trevo_commerce_core`
2. `trevo_commerce_payments_nepal`
3. `trevo_commerce_compliance_nepal`
4. `trevo_commerce_ops`
5. `trevo_whitelabel_nepal`
6. `trevo_hr_nepal`
7. `trevo_accounting_nepal`

`denimnation_ecommerce` remains the temporary source of truth while we extract features into these boundaries in a controlled way.

Runtime rule:

- the Trevo product stack should install Trevo apps only
- `denimnation_ecommerce`, `nepal_compliance_reference`, and `nepali_date_bridge` remain local reference sources during migration, not runtime app dependencies of the Trevo product

## Documentation Map

- [UNDERSTANDING.md](/Users/ashutoshneupane/Desktop/School_saas/UNDERSTANDING.md)
- [APP_LANDSCAPE.md](/Users/ashutoshneupane/Desktop/School_saas/APP_LANDSCAPE.md)
- [TREVO_SYSTEM_GUIDE.md](/Users/ashutoshneupane/Desktop/School_saas/TREVO_SYSTEM_GUIDE.md)
- [NEPAL_COMPLIANCE_PATTERNS.md](/Users/ashutoshneupane/Desktop/School_saas/NEPAL_COMPLIANCE_PATTERNS.md)
- [APP_DOCUMENTATION_STANDARD.md](/Users/ashutoshneupane/Desktop/School_saas/APP_DOCUMENTATION_STANDARD.md)
- [trevo_architecture/manifest.json](/Users/ashutoshneupane/Desktop/School_saas/trevo_architecture/manifest.json)
- [trevo_architecture/apps](/Users/ashutoshneupane/Desktop/School_saas/trevo_architecture/apps)

## Licensing Rule

`yarsa/nepal-compliance` is GPL-3.0. In this workspace we treat it as a reference for:

- compliance surface area
- app boundaries
- setup/reporting patterns
- engineering discipline

We do not copy its source code, SQL, DocType JSON, templates, or report definitions into Trevo.
# school_saas
