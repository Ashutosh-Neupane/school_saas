# ERPNext HRMS + K20 Pro Biometric Integration Guide

This guide details the end-to-end process of setting up the Frappe HRMS module in ERPNext and integrating it with the K20 Pro biometric attendance sync tool.

## Step 1 — Install HR/HRMS Module in ERPNext
1. Login to ERPNext as Administrator at `http://localhost:8080`.
2. Go to **Settings → Modules**.
3. Make sure **HR / HRMS** module is installed.
   - *Note: Our Docker setup automatically installs HRMS upon site creation (`create-site`), so this should already be present.*
4. If not installed/enabled, use **Module Setup → Install**.
5. Once installed, the HR module allows you to manage:
   - Employees
   - Attendance
   - Shifts
   - Leave and payroll

## Step 2 — Set Up Employees in ERPNext
1. Go to **HR → Employee → New**.
2. Enter the necessary details:
   - **Employee Name**
   - **Employee Number** (optional)
   - **Department / Designation**
   - **Biometric ID / Device ID** *(create a custom field if it doesn’t exist)*
3. Save the record.

> **Tip:** Keep the Device ID exactly the same as the K20 Pro User ID for successful mapping.

## Step 3 — Create Shift Types
1. Go to **HR → Shift Type → New**.
2. Define the shift parameters:
   - **Shift Name** (e.g., Morning Shift)
   - **Start Time / End Time**
   - *Optional:* breaks, grace period
3. Save.

## Step 4 — Assign Shifts to Employees
1. Go to **HR → Employee → Shift Assignment**.
2. Select the **Employee(s)** and assign the **Shift Type** created in Step 3.
3. Save.
*(This ensures ERPNext knows when employees are expected to work — necessary for attendance calculations).*

## Step 5 — Configure Auto Attendance
1. Go to **HR → Auto Attendance → Settings**.
2. Enable Auto Attendance.
3. Select the period and the employees/shifts for which attendance will be auto-generated.
*(ERPNext will use the Employee Checkin records synced from the K20 Pro to automatically mark Present / Absent / Late).*

## Step 6 — Integrate K20 Pro with ERPNext

There are two main options for bringing the K20 Pro data into ERPNext:

### A. Real-Time Sync (Recommended)
Our Docker environment natively runs the Biometric Sync Tool on a container that can reach the K20 Pro on your LAN.

1. Configure the connection (via `.env` and `local_config.py`):
   - **ERPNext site URL**: `http://localhost:8080`
   - **API Key & Secret**: (Generated from your `biometric_sync_user`)
   - **K20 Pro IP address**
   - **Device / Employee ID mapping**
2. Run the tool: `./docker-biometric.sh start`
   *(It fetches Employee Checkin logs in real-time and sends them to ERPNext automatically).*

### B. Manual Import (Alternative)
If real-time syncing isn't possible (e.g. strict networking limitations):
1. Export K20 Pro check-ins as a CSV or Excel file directly from the device/ZK software.
2. Go to **HR → Data Import → Employee Checkin**.
3. Upload the file and map the columns:
   - **Employee** → Employee Name / ID
   - **Date** → Check-in Date
   - **Time** → Check-in Time
*(Real-time sync is better for automation, whereas CSV import is typically for small setups or temporary workarounds).*

## Step 7 — Generate Attendance
1. Go to **HR → Auto Attendance** *(or use the Auto Attendance tool/button)*.
2. Select the desired **date range**.
3. Click **Generate Attendance**.
4. ERPNext uses the synced Employee Checkin logs to mark attendance automatically. Records will include Present / Absent / Late according to shifts rules defined.

## Step 8 — Review & Approve
1. Go to **HR → Attendance**.
2. Filter by employee or date.
3. Check the attendance records for correctness.
4. **Approve** if your workflow requires it.

## Step 9 — Understanding & Troubleshooting Logs

All biometric data from your K20 Pro devices is stored in a specific place in ERPNext called the **Employee Checkin** list.

### 1. Where to find the data?
- Search for **"Employee Checkin List"** in the top search bar.
- Here you will see a table with:
  - **Employee**: The name of the employee (automatically linked via Biometric ID).
  - **Log Type**: Whether it was an "IN" or "OUT" punch.
  - **Timestamp**: The exact date and time the person pressed their finger on the device.
  - **Device ID**: Which physical machine they used (e.g., `test_1` or `test_2`).

### 2. How the Log Sync works?
- **Polling**: Every 5 minutes, our system pings your devices.
- **Deduplication**: If a person accidentally punches twice in the same minute, ERPNext is smart enough to count it as just one log to avoid messing up your attendance.
- **Auto-Attendance**: Once these check-ins are in the system, ERPNext automatically compares them against the **Shift Type** start/end times to mark the person as Present, Late, or Absent.

### 3. Historical Backfill
If you need to pull older logs (e.g., for the past month), you can change the `IMPORT_START_DATE` in the `local_config.py` file to your desired date (format: `YYYYMMDD`). Once saved, the tool will "rewind" and grab those missing records.

### 4. Missing Log Type (IN/OUT)?
If you see the **Log Type** appearing empty in ERPNext, ensure that the `punch_direction` for that device is set to `'AUTO'` in your `local_config.py`. This allows the tool to map the machine's internal status codes (0, 1) to ERPNext's `IN` and `OUT` values.

---
*Generated by Antigravity AI for School_saas Integration*