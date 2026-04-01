#!/bin/bash

# Docker Biometric Sync Monitoring Dashboard
# Shows real-time status of the biometric sync integration

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m'

clear_screen() {
    clear
    echo -e "${BLUE}🐳 ERPNext + Biometric Sync Monitoring Dashboard${NC}"
    echo -e "${BLUE}=================================================${NC}"
    echo ""
}

show_service_status() {
    echo -e "${CYAN}📊 Service Status:${NC}"
    echo "-------------------"
    
    # Check if docker-compose is running
    if docker-compose -f docker-compose.enhanced.yml ps | grep -q "Up"; then
        echo -e "${GREEN}✅ Docker services are running${NC}"
    else
        echo -e "${RED}❌ Docker services are not running${NC}"
        return
    fi
    
    # Individual service status
    services=("frontend" "backend" "db" "biometric-sync")
    for service in "${services[@]}"; do
        if docker-compose -f docker-compose.enhanced.yml ps $service | grep -q "Up"; then
            echo -e "${GREEN}✅ $service${NC}"
        else
            echo -e "${RED}❌ $service${NC}"
        fi
    done
    echo ""
}

show_connectivity_status() {
    echo -e "${CYAN}🌐 Connectivity Status:${NC}"
    echo "------------------------"
    
    # Check ERPNext
    if curl -s http://localhost:8080 > /dev/null; then
        echo -e "${GREEN}✅ ERPNext accessible (http://localhost:8080)${NC}"
    else
        echo -e "${RED}❌ ERPNext not accessible${NC}"
    fi
    
    # Check K20 Pro (if configured)
    if [ -f ".env" ]; then
        source .env
        if [ -n "$K20PRO_IP" ] && [ "$K20PRO_IP" != "192.168.1.100" ]; then
            if ping -c 1 -W 1 $K20PRO_IP > /dev/null 2>&1; then
                echo -e "${GREEN}✅ K20 Pro reachable ($K20PRO_IP)${NC}"
            else
                echo -e "${RED}❌ K20 Pro not reachable ($K20PRO_IP)${NC}"
            fi
        else
            echo -e "${YELLOW}⚠️  K20 Pro IP not configured${NC}"
        fi
    else
        echo -e "${YELLOW}⚠️  Configuration file not found${NC}"
    fi
    echo ""
}

show_sync_logs() {
    echo -e "${CYAN}📝 Recent Sync Logs:${NC}"
    echo "---------------------"
    
    # Get last 10 lines of biometric sync logs
    if docker-compose -f docker-compose.enhanced.yml ps biometric-sync | grep -q "Up"; then
        docker-compose -f docker-compose.enhanced.yml logs --tail=10 biometric-sync | tail -10
    else
        echo -e "${RED}❌ Biometric sync service not running${NC}"
    fi
    echo ""
}

show_resource_usage() {
    echo -e "${CYAN}💻 Resource Usage:${NC}"
    echo "-------------------"
    
    # Docker container stats
    if command -v docker &> /dev/null; then
        docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}" | head -6
    else
        echo -e "${RED}❌ Docker not available${NC}"
    fi
    echo ""
}

show_quick_actions() {
    echo -e "${CYAN}⚡ Quick Actions:${NC}"
    echo "------------------"
    echo "r - Restart services"
    echo "l - Show full logs"
    echo "s - Show sync logs only"
    echo "t - Test K20 Pro connectivity"
    echo "c - Configure settings"
    echo "q - Quit"
    echo ""
}

handle_input() {
    read -t 1 -n 1 key
    case $key in
        r|R)
            echo "🔄 Restarting services..."
            ./docker-biometric.sh restart
            sleep 3
            ;;
        l|L)
            echo "📋 Showing full logs (Ctrl+C to return)..."
            ./docker-biometric.sh logs
            ;;
        s|S)
            echo "📋 Showing sync logs (Ctrl+C to return)..."
            ./docker-biometric.sh sync-logs
            ;;
        t|T)
            echo "🔍 Testing connectivity..."
            ./docker-biometric.sh test
            sleep 3
            ;;
        c|C)
            echo "⚙️  Opening configuration..."
            ./docker-biometric.sh config
            sleep 3
            ;;
        q|Q)
            echo "👋 Goodbye!"
            exit 0
            ;;
    esac
}

# Main monitoring loop
main() {
    echo -e "${GREEN}Starting monitoring dashboard...${NC}"
    echo "Press 'q' to quit, or see quick actions below"
    sleep 2
    
    while true; do
        clear_screen
        show_service_status
        show_connectivity_status
        show_sync_logs
        show_resource_usage
        show_quick_actions
        
        echo -e "${PURPLE}Last updated: $(date)${NC}"
        echo -e "${YELLOW}Refreshing in 10 seconds... (press any key for actions)${NC}"
        
        handle_input
        
        sleep 10
    done
}

# Check if required files exist
if [ ! -f "docker-compose.enhanced.yml" ]; then
    echo -e "${RED}❌ docker-compose.enhanced.yml not found${NC}"
    echo "Please run this script from the project root directory"
    exit 1
fi

if [ ! -f "docker-biometric.sh" ]; then
    echo -e "${RED}❌ docker-biometric.sh not found${NC}"
    echo "Please ensure all setup files are present"
    exit 1
fi

# Start monitoring
main