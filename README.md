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

## Running it

`denimnation_ecommerce` is recorded as a Git link without a `.gitmodules` entry, so a fresh clone leaves that folder empty. Clone the app into `denimnation_ecommerce/` first; the Docker build copies it from there.

```bash
cp .env.example .env      # fill in the values; .env is ignored by Git
docker compose -f docker-compose.enhanced.yml build
docker compose -f docker-compose.enhanced.yml up -d
```

The images are based on `frappe/erpnext:v16.63.0` with HRMS from its `version-16` branch.

Validate the blueprint and scaffold with:

```bash
python3 -m unittest discover -s tests
```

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

- [UNDERSTANDING.md](./UNDERSTANDING.md)
- [APP_LANDSCAPE.md](./APP_LANDSCAPE.md)
- [TREVO_SYSTEM_GUIDE.md](./TREVO_SYSTEM_GUIDE.md)
- [NEPAL_COMPLIANCE_PATTERNS.md](./NEPAL_COMPLIANCE_PATTERNS.md)
- [APP_DOCUMENTATION_STANDARD.md](./APP_DOCUMENTATION_STANDARD.md)
- [trevo_architecture/manifest.json](./trevo_architecture/manifest.json)
- [trevo_architecture/apps](./trevo_architecture/apps)

## Licensing Rule

`yarsa/nepal-compliance` is GPL-3.0. In this workspace we treat it as a reference for:

- compliance surface area
- app boundaries
- setup/reporting patterns
- engineering discipline

We do not copy its source code, SQL, DocType JSON, templates, or report definitions into Trevo.
