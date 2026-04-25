/*
Source notes for the production date control override loaded from:
  /assets/nepali_date_bridge/nepali_calendar.js

This file documents the bridge-owned ControlDate strategy:
- preserve native Frappe ControlDate behavior in AD mode
- add BS-only rendering without storing BS in the database
- add a Hybrid toggle that switches UI mode while keeping the AD value synced
- fail safely back to native ControlDate when bridge services are unavailable
*/
