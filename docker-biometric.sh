#!/bin/bash

# Docker Biometric Integration Management Script
# This script manages the ERPNext + Biometric Sync Docker setup

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_status() { echo -e "${GREEN}✅ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }

show_help() {
    echo "🐳 ERPNext + Biometric Sync Docker Management"
    echo "============================================="
    echo ""
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  setup     - Initial setup and configuration"
    echo "  start     - Start all services"
    echo "  stop      - Stop all services"
    echo "  restart   - Restart all services"
    echo "  logs      - Show logs for all services"
    echo "  sync-logs - Show biometric sync logs only"
    echo "  status    - Show status of all services"
    echo "  config    - Configure biometric sync settings"
    echo "  test      - Test K20 Pro connectivity"
    echo "  check-hrms - Check HRMS installation status"
    echo "  clean     - Clean up containers and volumes"
    echo "  help      - Show this help message"
    echo ""
}

setup_config() {
    print_info "Setting up biometric sync configuration..."
    
    if [ ! -f ".env" ]; then
        cp .env.template .env
        print_warning "Created .env file from template"
        print_info "Please edit .env file with your settings before continuing"
        return 1
    fi
    
    # Source environment variables
    source .env
    
    # Update local_config.py with environment variables
    cat > biometric-attendance-sync-tool/local_config.py << EOF
# Auto-generated configuration from Docker environment
import os

# ERPNext related configs
ERPNEXT_API_KEY = '${ERPNEXT_API_KEY}'
ERPNEXT_API_SECRET = '${ERPNEXT_API_SECRET}'
ERPNEXT_URL = '${ERPNEXT_URL}'
ERPNEXT_VERSION = ${ERPNEXT_VERSION}

# operational configs
PULL_FREQUENCY = ${PULL_FREQUENCY}  # in minutes
LOGS_DIRECTORY = '${LOGS_DIRECTORY}'
IMPORT_START_DATE = '${IMPORT_START_DATE:-None}'

# Biometric device configuration
devices = [
    {
        'device_id': 'test_1',
        'ip': '${K20PRO_IP_1}',
        'punch_direction': None,
        'clear_from_device_on_fetch': False,
        'latitude': 0.0000,
        'longitude': 0.0000
    },
    {
        'device_id': 'test_2',
        'ip': '${K20PRO_IP_2}',
        'punch_direction': None,
        'clear_from_device_on_fetch': False,
        'latitude': 0.0000,
        'longitude': 0.0000
    }
]

# Shift type mapping
shift_type_device_mapping = [
    {'shift_type_name': ['Morning Shift', 'Evening Shift'], 'related_device_id': ['test_1', 'test_2']}
]

# Exception handling
allowed_exceptions = [1, 2, 3]
EOF
    
    print_status "Configuration updated successfully"
}

start_services() {
    print_info "Starting ERPNext + Biometric Sync services..."
    
    # Check if configuration is ready
    if ! setup_config; then
        return 1
    fi
    
    # Start services using the enhanced compose file
    docker-compose -f docker-compose.enhanced.yml up -d
    
    print_status "Services started successfully"
    print_info "ERPNext will be available at: http://localhost:8080"
    print_info "Default login: Administrator / admin"
    
    # Wait a moment and show status
    sleep 5
    show_status
}

stop_services() {
    print_info "Stopping all services..."
    docker-compose -f docker-compose.enhanced.yml down
    print_status "Services stopped"
}

restart_services() {
    print_info "Restarting services..."
    stop_services
    sleep 2
    start_services
}

show_logs() {
    print_info "Showing logs for all services..."
    docker-compose -f docker-compose.enhanced.yml logs -f
}

show_sync_logs() {
    print_info "Showing biometric sync logs..."
    docker-compose -f docker-compose.enhanced.yml logs -f biometric-sync
}

show_status() {
    print_info "Service Status:"
    echo ""
    docker-compose -f docker-compose.enhanced.yml ps
    echo ""
    
    # Check ERPNext accessibility
    if curl -s http://localhost:8080 > /dev/null; then
        print_status "ERPNext is accessible at http://localhost:8080"
    else
        print_warning "ERPNext is not yet accessible (may still be starting up)"
    fi
    
    # Check biometric sync service
    if docker-compose -f docker-compose.enhanced.yml ps biometric-sync | grep -q "Up"; then
        print_status "Biometric sync service is running"
    else
        print_warning "Biometric sync service is not running"
    fi
}

test_connectivity() {
    print_info "Testing K20 Pro connectivity..."
    
    if [ ! -f ".env" ]; then
        print_error ".env file not found. Run 'setup' first."
        return 1
    fi
    
    source .env
    
    if ping -c 1 -W 1 $K20PRO_IP > /dev/null 2>&1; then
        print_status "K20 Pro device is reachable at $K20PRO_IP"
    else
        print_error "Cannot reach K20 Pro device at $K20PRO_IP"
        print_info "Please check:"
        echo "  1. Device is powered on"
        echo "  2. Device is connected to network"
        echo "  3. IP address is correct in .env file"
    fi
}

configure_interactive() {
    print_info "Interactive Configuration Setup"
    echo "==============================="
    
    # Get K20 Pro IP
    read -p "Enter K20 Pro device IP address: " k20pro_ip
    
    # Get API credentials
    read -p "Enter ERPNext API Key: " api_key
    read -p "Enter ERPNext API Secret: " api_secret
    
    # Create .env file
    cat > .env << EOF
# ERPNext Configuration
ERPNEXT_URL=http://localhost:8080
ERPNEXT_API_KEY=$api_key
ERPNEXT_API_SECRET=$api_secret
ERPNEXT_VERSION=16

# K20 Pro Device Configuration
K20PRO_IP=$k20pro_ip
K20PRO_PORT=4370

# Sync Configuration
PULL_FREQUENCY=5
IMPORT_START_DATE=

# Logging
LOGS_DIRECTORY=/app/logs
LOG_LEVEL=INFO

# Docker specific
PYTHONUNBUFFERED=1
EOF
    
    print_status "Configuration saved to .env file"
    
    # Test connectivity
    test_connectivity
}

clean_up() {
    print_warning "This will remove all containers and volumes. Are you sure? (y/N)"
    read -r response
    if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
        print_info "Cleaning up..."
        docker-compose -f docker-compose.enhanced.yml down -v
        docker system prune -f
        print_status "Cleanup completed"
    else
        print_info "Cleanup cancelled"
    fi
}

# Main command handling
case "${1:-help}" in
    setup)
        configure_interactive
        ;;
    start)
        start_services
        ;;
    stop)
        stop_services
        ;;
    restart)
        restart_services
        ;;
    logs)
        show_logs
        ;;
    sync-logs)
        show_sync_logs
        ;;
    status)
        show_status
        ;;
    config)
        configure_interactive
        ;;
    test)
        test_connectivity
        ;;
    check-hrms)
        ./check_hrms.sh
        ;;
    clean)
        clean_up
        ;;
    help|*)
        show_help
        ;;
esac