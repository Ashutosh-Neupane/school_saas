# School SaaS Workspace

This workspace is being narrowed to a clean Nepal-focused ecommerce baseline.

Current app scope:

- `denimnation_ecommerce`: the main ecommerce customization app
- `nepali_date_bridge`: a small shared Nepali date utility app

Infrastructure kept on purpose:

- `Dockerfile`
- `docker-compose.enhanced.yml`

Top-level guides:

- `UNDERSTANDING.md`: architecture direction, app split, and implementation method
- `APP_DOCUMENTATION_STANDARD.md`: the documentation contract every future app should follow

Important constraint:

- The `yarsa/nepal-compliance` project is GPL-3.0 licensed. We can study its structure, compliance coverage, and engineering patterns, but we should not copy its code into a commercial app unless you intentionally adopt GPL obligations for your own distribution.
