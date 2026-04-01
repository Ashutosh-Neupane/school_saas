# Hide Frappe/ERPNext Branding - Replace with "Ops Agora"

## Setup Instructions

1. **Start your Docker containers:**
   ```bash
   docker compose up -d
   ```

2. **Wait for the site to be fully initialized** (check logs):
   ```bash
   docker compose logs -f create-site
   ```

3. **Apply the custom branding:**
   ```bash
   bash apply_branding.sh
   ```

4. **Clear browser cache and reload** the ERPNext page.

## What This Does

- Hides the "About" menu item
- Hides the "Help" dropdown
- Replaces all visible "Frappe" and "ERPNext" text with "Ops Agora"
- Hides footer branding
- Changes the About dialog to show "Ops Agora"

## Troubleshooting

If changes don't appear:
```bash
docker compose exec backend bench --site localhost clear-cache
docker compose restart backend frontend
```

## Manual Application (Alternative)

If the script doesn't work, apply manually:

1. Login to ERPNext as Administrator
2. Go to **Website Settings**
3. Scroll to **Custom HTML** section
4. Paste the contents of `custom_scripts/hide_frappe_branding.css` wrapped in `<style>` tags into **Custom HTML Head**
5. Paste the contents of `custom_scripts/hide_frappe_branding.js` wrapped in `<script>` tags into **Custom HTML Body**
6. Save and clear cache
