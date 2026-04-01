#!/bin/bash

# HRMS Installation Check and Setup Script for ERPNext Docker
# This script checks if HRMS is installed and installs it if needed

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_status() { echo -e "${GREEN}✅ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }

check_erpnext_running() {
    print_info "Checking if ERPNext is running..."
    
    if curl -s http://localhost:8080 > /dev/null; then
        print_status "ERPNext is accessible at http://localhost:8080"
        return 0
    else
        print_error "ERPNext is not accessible. Please start it first:"
        echo "  docker-compose up -d"
        echo "  OR"
        echo "  ./docker-biometric.sh start"
        return 1
    fi
}

check_hrms_installed() {
    print_info "Checking HRMS installation status..."
    
    # Check if HRMS app is installed
    if docker-compose -f docker-compose.enhanced.yml exec -T backend bench --site localhost list-apps 2>/dev/null | grep -q "hrms"; then
        print_status "HRMS app is installed"
        
        # Check if it's also enabled/working
        if docker-compose -f docker-compose.enhanced.yml exec -T backend bench --site localhost list-apps 2>/dev/null | grep "hrms" | grep -q "installed"; then
            print_status "HRMS app is properly installed and enabled"
            return 0
        else
            print_warning "HRMS app found but may not be properly enabled"
            return 1
        fi
    else
        print_error "HRMS app is NOT installed"
        print_info "ERPNext v14+ requires separate HRMS app installation"
        return 1
    fi
}

check_hr_module_enabled() {
    print_info "Checking if HR module is enabled..."
    
    # This would require API call to check module status
    # For now, we'll provide manual instructions
    print_warning "Please verify HR module manually in ERPNext:"
    echo "  1. Login to http://localhost:8080"
    echo "  2. Go to Settings → Modules"
    echo "  3. Look for 'HR' or 'HRMS' module"
    echo "  4. If not enabled, click to enable it"
}

install_hrms_if_needed() {
    print_info "Installing HRMS app (required for biometric integration)..."
    
    # Check if HRMS is already installed
    if docker-compose -f docker-compose.enhanced.yml exec -T backend bench --site localhost list-apps 2>/dev/null | grep -q "hrms"; then
        print_status "HRMS app is already installed"
        return 0
    fi
    
    print_info "HRMS not found. Installing HRMS app..."
    
    # Get HRMS app from GitHub
    print_info "Step 1: Downloading HRMS app..."
    if docker-compose -f docker-compose.enhanced.yml exec -T backend bench get-app hrms --branch version-15; then
        print_status "HRMS app downloaded successfully"
    else
        print_error "Failed to download HRMS app"
        print_info "Trying alternative method..."
        if docker-compose -f docker-compose.enhanced.yml exec -T backend bench get-app https://github.com/frappe/hrms; then
            print_status "HRMS app downloaded via GitHub URL"
        else
            print_error "Failed to download HRMS app via both methods"
            return 1
        fi
    fi
    
    # Install HRMS on the site
    print_info "Step 2: Installing HRMS on site..."
    if docker-compose -f docker-compose.enhanced.yml exec -T backend bench --site localhost install-app hrms; then
        print_status "HRMS app installed on site successfully"
    else
        print_error "Failed to install HRMS app on site"
        return 1
    fi
    
    # Build assets
    print_info "Step 3: Building frontend assets..."
    if docker-compose -f docker-compose.enhanced.yml exec -T backend bench build --app hrms; then
        print_status "HRMS assets built successfully"
    else
        print_warning "Asset building failed, but HRMS may still work"
    fi
    
    # Restart services to load new app
    print_info "Step 4: Restarting services..."
    docker-compose -f docker-compose.enhanced.yml restart backend frontend websocket
    
    # Wait for services to restart
    print_info "Waiting for services to restart..."
    sleep 10
    
    # Verify installation
    if docker-compose -f docker-compose.enhanced.yml exec -T backend bench --site localhost list-apps | grep -q "hrms"; then
        print_status "HRMS installation completed successfully!"
        print_info "HRMS app is now available in ERPNext"
        return 0
    else
        print_error "HRMS installation verification failed"
        return 1
    fi
}

setup_hr_basics() {
    print_info "Setting up basic HR configuration..."
    
    cat << EOF

📋 Manual HR Setup Required:
============================

Please complete these steps in ERPNext:

1. 🌐 Login to ERPNext:
   URL: http://localhost:8080
   Username: Administrator
   Password: admin

2. 📦 Enable HR Module:
   - Go to Settings → Modules
   - Find "HR" or "HRMS" module
   - Click to enable if not already enabled

3. 👥 Create API User for Biometric Sync:
   - Go to Settings → Users → Add User
   - Username: biometric_sync_user
   - Email: biometric@yourcompany.com
   - Role: System Manager (or custom role with HR permissions)

4. 🔑 Generate API Keys:
   - Go to the user profile → API Access
   - Click "Generate Keys"
   - Copy API Key and API Secret for biometric sync setup

5. 👤 Create Employees:
   - Go to HR → Employee → New
   - Add employees with Biometric ID matching K20 Pro User IDs

6. ⏰ Create Shift Types:
   - Go to HR → Shift Type → New
   - Create shifts (e.g., Morning Shift: 09:00-17:00)

7. 📅 Assign Shifts:
   - Go to HR → Shift Assignment
   - Assign shifts to employees

8. 🤖 Enable Auto Attendance:
   - Go to HR → Auto Attendance Settings
   - Enable auto attendance generation

EOF
}

create_hrms_verification_script() {
    print_info "Creating HRMS verification script..."
    
    cat > verify_hrms.py << 'EOF'
#!/usr/bin/env python3
"""
HRMS Verification Script
Checks if HRMS/HR functionality is available in ERPNext
"""

import requests
import json
import sys

def check_hrms_api():
    """Check if HR-related APIs are available"""
    base_url = "http://localhost:8080"
    
    # Test endpoints that should exist if HRMS is working
    test_endpoints = [
        "/api/resource/Employee",
        "/api/resource/Shift Type", 
        "/api/resource/Employee Checkin",
        "/api/resource/Attendance"
    ]
    
    print("🔍 Testing HRMS API endpoints...")
    
    for endpoint in test_endpoints:
        try:
            response = requests.get(f"{base_url}{endpoint}", timeout=5)
            if response.status_code in [200, 403]:  # 200 = OK, 403 = needs auth (but endpoint exists)
                print(f"✅ {endpoint} - Available")
            else:
                print(f"❌ {endpoint} - Not available (Status: {response.status_code})")
        except requests.exceptions.RequestException as e:
            print(f"❌ {endpoint} - Connection error: {e}")
    
    print("\n📋 HRMS Status Summary:")
    print("If you see ✅ for all endpoints above, HRMS is properly installed.")
    print("If you see ❌, you may need to install or enable HRMS module.")

if __name__ == "__main__":
    check_hrms_api()
EOF
    
    chmod +x verify_hrms.py
    print_status "Created verify_hrms.py script"
}

main() {
    echo -e "${BLUE}🏥 ERPNext HRMS Installation Check${NC}"
    echo -e "${BLUE}===================================${NC}"
    echo ""
    
    # Check if ERPNext is running
    if ! check_erpnext_running; then
        exit 1
    fi
    
    # Check HRMS installation
    if check_hrms_installed; then
        print_status "HRMS appears to be available"
    else
        print_warning "HRMS may not be installed"
        
        read -p "Would you like to attempt HRMS installation? (y/N): " install_hrms
        if [[ $install_hrms =~ ^[Yy]$ ]]; then
            install_hrms_if_needed
        fi
    fi
    
    # Create verification script
    create_hrms_verification_script
    
    # Show manual setup steps
    setup_hr_basics
    
    echo ""
    print_info "Next steps:"
    echo "1. Run: python3 verify_hrms.py (to test HRMS APIs)"
    echo "2. Complete manual HR setup in ERPNext web interface"
    echo "3. Run: ./docker-biometric.sh setup (to configure biometric sync)"
    
    echo ""
    print_status "HRMS check completed!"
}

# Run main function
main "$@"
EOF