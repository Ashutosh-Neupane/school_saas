# Whitelabel App for ERPNext v16

This app hides Frappe/ERPNext branding and replaces it with "Ops Agora" (or your custom brand name).

## Installation in Docker

1. **Copy the app to your Docker container:**
   ```bash
   docker cp whitelabel_v16 school_saas-backend-1:/home/frappe/frappe-bench/apps/whitelabel
   ```

2. **Install the app:**
   ```bash
   docker compose exec backend bash -c "cd /home/frappe/frappe-bench && bench get-app /home/frappe/frappe-bench/apps/whitelabel"
   docker compose exec backend bench --site localhost install-app whitelabel
   ```

3. **Build assets:**
   ```bash
   docker compose exec backend bench --site localhost clear-cache
   docker compose exec backend bench build --app whitelabel
   ```

4. **Restart containers:**
   ```bash
   docker compose restart backend frontend
   ```

5. **Configure settings:**
   - Login as Administrator
   - Go to: Whitelabel Setting
   - Set your brand name (default: "Ops Agora")
   - Enable "Replace Frappe/ERPNext Text"
   - Save

## Features

- Hides "About" menu
- Hides "Help" dropdown
- Replaces all Frappe/ERPNext text with your brand name
- Hides footer branding
- Custom navbar colors and title
- Logo size customization

## Settings

Access via: **Whitelabel Setting** (Single DocType)

- **Brand Name**: Your company name (default: Ops Agora)
- **Show Help Menu**: Toggle help menu visibility
- **Replace Frappe/ERPNext Text**: Auto-replace text throughout the app
- **Logo Width/Height**: Customize logo dimensions
- **Navbar Background Color**: Custom navbar color
- **Custom Navbar Title**: Add custom text to navbar
