# trevo_whitelabel API Reference

## Public API Groups

- site configuration reads
- homepage configuration reads
- optional brand metadata reads for storefronts

## Expected Endpoints

- `get_site_config`
- `get_homepage_config`

## Auth Rules

- read endpoints may be guest-safe when serving storefront rendering
- write flows should stay desk-only

## Important Side Effects

- affects rendered storefront presentation
- should not create financial or compliance side effects
