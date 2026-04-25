# trevo_commerce_compliance_nepal API Reference

## Public API Groups

- compliance health checks
- CBMS connection testing
- sync status and log retrieval
- compliance retry or support actions

## Expected Endpoints

- `test_cbms_connection`
- `get_cbms_logs`

## Auth Rules

- desk-only by default
- no public storefront access unless a read-only compliance badge is intentionally exposed

## Important Side Effects

- can change fiscal sync state
- can log compliance failures
- may block fiscally invalid pricing outcomes
