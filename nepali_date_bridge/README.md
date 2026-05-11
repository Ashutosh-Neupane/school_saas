# 🇳🇵 Nepali Date Bridge

A high-performance, resilient Nepali (Bikram Sambat) date integration for the **Trevo (Frappe)** ecosystem. This app provides a seamless hybrid experience for handling both Gregorian (AD) and Nepali (BS) dates within a single field.

## 🚀 Key Features

- **Hybrid Single-Field Logic**: Switch between AD and BS modes on any date field with a single click. No redundant database fields required.
- **Perfect Dual-Date Calendar**: A premium, custom-rendered calendar that displays both **Nepali (BS) dates** and **English (AD) days** in a single view.
- **Global Settings**: Configure system-wide defaults via the `Nepali Date Settings` DocType.
- **Resilient UI Patching**: Uses aggressive focus-hijacking to ensure the Nepali calendar always takes precedence over the default Frappe datepicker when active.
- **Optimized for Trevo**: Emerald Green aesthetics, responsive layouts, and zero-drift positioning.

## ⚙️ Configuration

Search for **Nepali Date Settings** in the Trevo awesomebar to configure:
1.  **Default Calendar View**: Set the initial mode (AD or BS) for all date fields globally.
2.  **Fiscal Year Start Month**: Define your financial calendar (e.g., Baisakh or Shrawan).
3.  **Date Format**: Customize the display format for Nepali dates.

## 🧠 Date Calculation Logic

The Nepali Date Bridge uses a mathematically rigorous conversion system to ensure 100% accuracy between the Bikram Sambat (BS) and Gregorian (AD) calendars.

### 1. Reference Data & Accuracy
Unlike the Gregorian calendar, which follows a fixed leap-year rule, the Bikram Sambat calendar depends on precise astronomical observations of the solar cycle. To maintain accuracy, the app utilizes a verified mapping table covering **BS years 1970 to 2099**. This table specifies the exact number of days in every month for every year in that range.

### 2. The Conversion Algorithm
The conversion is performed using a **Reference Date Anchor** approach:
- **Anchor Point**: The system uses `1944-01-01 AD` (which corresponds to `2000-09-17 BS`) as its fixed mathematical anchor.
- **AD to BS**: To convert an English date, the system calculates the total number of days elapsed since the anchor. It then "walks" through the BS mapping table, consuming those days month-by-month and year-by-year until the remaining days represent the current BS day.
- **BS to AD**: The reverse process calculates the total days from the BS anchor and adds them to the starting Gregorian Date object in Python/JS.

### 3. Hybrid Synchronization
- **Storage**: All dates are stored in the database as standard **Gregorian (AD)** strings (ISO format: `YYYY-MM-DD`). This ensures that Frappe's native reports, sorting, and background jobs remain unaffected.
- **Frontend Interception**: When a field is switched to **BS Mode**, the JS bridge intercepts the value, converts it on-the-fly, and displays the BS string to the user. When the user selects a date from the Nepali calendar, it is converted back to AD immediately before being saved to the model.

## 🛠️ Technical Details

### Frontend Architecture
- **ControlDate Patching**: The app patches `frappe.ui.form.ControlDate` to intercept focus events and suppress the native `air-datepicker`.
- **Custom Renderer**: Built with CSS Grid and Flexbox for a lightweight, performant, and perfectly aligned calendar experience.
- **Event Stack Optimization**: Custom listeners are injected at the front of the jQuery event stack to ensure reliable overrides.

### API Bridge
- **Python-JS Bridge**: High-speed conversion between AD and BS using the `nepali` library.
- **Server-Side Conversion**: Exposed via `@frappe.whitelist` methods in `nepali_date_bridge.api.convert`.

## 📦 Installation

```bash
bench get-app nepali_date_bridge
bench install-app nepali_date_bridge
bench migrate
```

## 📜 Usage

Once installed, every Date field in your Trevo system will have an **AD/BS Toggle** button.
- Click the toggle to switch modes.
- In **BS Mode**, click the field to open the **Dual-Date Nepali Calendar**.
- The value is stored in the database as a standard ISO date (AD), ensuring compatibility with all reports and background logic.

---
*Built with ❤️ for the Trevo Ecosystem.*
# NepaliData
