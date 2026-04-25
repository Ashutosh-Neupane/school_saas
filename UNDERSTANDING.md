# Understanding The Direction

This file is now the short workspace guide. The deeper explanation lives in:

- [APP_LANDSCAPE.md](/Users/ashutoshneupane/Desktop/School_saas/APP_LANDSCAPE.md)
- [TREVO_SYSTEM_GUIDE.md](/Users/ashutoshneupane/Desktop/School_saas/TREVO_SYSTEM_GUIDE.md)
- [NEPAL_COMPLIANCE_PATTERNS.md](/Users/ashutoshneupane/Desktop/School_saas/NEPAL_COMPLIANCE_PATTERNS.md)
- [trevo_architecture/manifest.json](/Users/ashutoshneupane/Desktop/School_saas/trevo_architecture/manifest.json)

## 1. Current Working Baseline

We are intentionally keeping the workspace small:

- `denimnation_ecommerce`
- `nepali_date_bridge`
- `Dockerfile`
- `docker-compose.enhanced.yml`

## 2. Core Insight

The current ecommerce app is feature-rich enough, but it is not shaped safely. The goal is not to rebuild all behavior at once. The goal is to convert the current feature inventory into a maintainable Trevo app suite.

## 3. Target Apps

The Trevo suite is planned as:

1. `trevo_commerce_core`
2. `trevo_commerce_payments_nepal`
3. `trevo_commerce_compliance_nepal`
4. `trevo_commerce_ops`
5. `trevo_whitelabel`
6. `trevo_hr_nepal`
7. `trevo_accounting_nepal`

## 4. Boundary Rule

Any new feature should first answer:

- which app owns it
- which settings document owns it
- whether it changes ledger or compliance state
- which documentation files must be updated

If those answers are unclear, the feature is not ready to implement.

## 5. GPL Safety Rule

`yarsa/nepal-compliance` may be studied for:

- patterns
- naming direction
- coverage checklists
- app decomposition

It must not be copied into proprietary Trevo code.

## 6. Immediate Next Steps

1. keep `denimnation_ecommerce` as the source inventory
2. treat `nepali_date_bridge` as shared foundation
3. extract payments first
4. extract compliance second
5. extract whitelabel third
6. extract ops fourth
7. rename and harden the remaining core
