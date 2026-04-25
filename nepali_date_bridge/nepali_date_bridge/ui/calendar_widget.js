/*
Source notes for the production widget runtime loaded from:
  /assets/nepali_date_bridge/nepali_calendar.js

This file documents the bridge-owned calendar widget responsibilities:
- patch Nepali month labels for UX consistency
- hydrate shared calendar metadata from the bridge API
- initialize the Nepali grid widget for BS-only and Hybrid modes
- keep BS display values synced while AD remains the stored DB value
*/
