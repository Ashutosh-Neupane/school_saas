# 🐳 Docker Integration Guide: ERPNext + K20 Pro Biometric Sync

## 📋 What This Setup Does

This Docker integration automatically syncs attendance data from your K20 Pro biometric device to ERPNext running in Docker containers. Here's the complete workflow:

```
K20 Pro Device → Biometric Sync Container → ERPNext Container → Attendance Records → Payroll
```

## 🏗️ Architecture Overview

### Docker Services:
1. **ERPNext Services** (existing):
   - `frontend` - Nginx proxy (port 8080)
   - `backend` - ERPNext application server
   - `db` - MariaDB database
   - `redis-cache` & `redis-queue` - Redis services
   - `scheduler` - Background job scheduler
   - `websocket` - Real-time communication

2. **Biometric Sync Service** (new):
   - `biometric-sync` - Python service that polls K20 Pro device
   - Runs on host network to access local devices
   - Automatically restarts if it fails
   - Includes health monitoring

### Data Flow:
1. Employee punches in/out on K20 Pro device
2. Biometric sync service polls device every 5 minutes
3. New punch records are sent to ERPNext via API
4. ERPNext creates Employee Checkin records
5. Auto Attendance generates attendance based on shifts
6. Attendance data feeds into payroll calculations

## 🚀 Quick Start

### Step 1: Initial Setup
```bash
# Run the interactive setup
./docker-biometric.sh setup
```

This will ask for:
- K20 Pro device IP address
- ERPNext API key and secret

### Step 2: Start All Services
```bash
# Start ERPNext + Biometric Sync
./docker-biometric.sh start
```

### Step 3: Monitor Services
```bash
# Open monitoring dashboard
./monitor-biometric.sh
```

## 📁 File Structure

```
School_saas/
├── docker-compose.enhanced.yml    # Enhanced Docker Compose with biometric sync
├── docker-biometric.sh           # Management script
├── monitor-biometric.sh          # Monitoring dashboard
├── .env.template                 # Environment variables template
├── .env                         # Your configuration (created during setup)
├── biometric-attendance-sync-tool/
│   ├── Dockerfile               # Biometric sync container
│   ├── local_config.py         # Auto-generated config
│   ├── health_check.py         # Container health monitoring
│   └── logs/                   # Sync service logs
└── DOCKER_INTEGRATION_GUIDE.md  # This file
```

## ⚙️ Configuration Details

### Environment Variables (.env file):
```bash
# ERPNext Configuration
ERPNEXT_URL=http://localhost:8080
ERPNEXT_API_KEY=your_api_key_here
ERPNEXT_API_SECRET=your_api_secret_here
ERPNEXT_VERSION=14

# K20 Pro Device Configuration
K20PRO_IP=192.168.1.100          # Your device IP
K20PRO_PORT=4370

# Sync Configuration
PULL_FREQUENCY=5                  # Poll every 5 minutes
IMPORT_START_DATE=               # Optional: start date for imports

# Logging
LOGS_DIRECTORY=/app/logs
LOG_LEVEL=INFO
```

### Auto-Generated local_config.py:
The system automatically creates the Python configuration file from your environment variables.

## 🔧 Management Commands

### Basic Operations:
```bash
./docker-biometric.sh start      # Start all services
./docker-biometric.sh stop       # Stop all services
./docker-biometric.sh restart    # Restart all services
./docker-biometric.sh status     # Show service status
```

### Monitoring & Debugging:
```bash
./docker-biometric.sh logs       # Show all service logs
./docker-biometric.sh sync-logs  # Show biometric sync logs only
./docker-biometric.sh test       # Test K20 Pro connectivity
./monitor-biometric.sh           # Interactive monitoring dashboard
```

### Configuration:
```bash
./docker-biometric.sh config     # Interactive configuration
./docker-biometric.sh setup      # Full setup wizard
```

### Maintenance:
```bash
./docker-biometric.sh clean      # Remove containers and volumes
```

## 📊 Monitoring Dashboard

The monitoring dashboard (`./monitor-biometric.sh`) provides:

- **Service Status**: All Docker containers
- **Connectivity**: ERPNext and K20 Pro device
- **Recent Logs**: Last 10 sync log entries
- **Resource Usage**: CPU and memory usage
- **Quick Actions**: Restart, view logs, test connectivity

### Dashboard Controls:
- `r` - Restart services
- `l` - Show full logs
- `s` - Show sync logs only
- `t` - Test K20 Pro connectivity
- `c` - Configure settings
- `q` - Quit

## 🔍 Understanding What's Happening

### 1. Container Startup Sequence:
```
1. Database (MariaDB) starts
2. Redis services start
3. ERPNext configurator runs
4. ERPNext site creation
5. ERPNext services (backend, frontend, etc.)
6. Biometric sync service starts
```

### 2. Biometric Sync Process:
```
Every 5 minutes:
1. Connect to K20 Pro device (IP: your_device_ip)
2. Fetch new punch records
3. Map device User IDs to ERPNext Employee IDs
4. Create Employee Checkin records in ERPNext
5. Log results and errors
```

### 3. ERPNext Processing:
```
When new Employee Checkin records arrive:
1. Auto Attendance service processes them
2. Compares with assigned shift times
3. Marks attendance as Present/Absent/Late
4. Updates attendance records
5. Data becomes available for payroll
```

## 🚨 Troubleshooting

### Common Issues:

#### 1. Biometric Sync Service Won't Start
**Check:**
- K20 Pro device IP is correct in `.env`
- Device is powered on and connected to network
- API credentials are valid

**Debug:**
```bash
./docker-biometric.sh sync-logs
```

#### 2. No Attendance Records Created
**Check:**
- Employee Biometric IDs match K20 Pro User IDs exactly
- Shift types are configured in ERPNext
- Shift assignments are made for employees
- Auto Attendance is enabled

#### 3. ERPNext Not Accessible
**Check:**
```bash
./docker-biometric.sh status
curl http://localhost:8080
```

#### 4. K20 Pro Device Not Reachable
**Test:**
```bash
./docker-biometric.sh test
ping your_k20pro_ip
```

### Log Locations:
- **Biometric Sync Logs**: `biometric-attendance-sync-tool/logs/`
- **ERPNext Logs**: Docker container logs
- **Container Logs**: `docker-compose logs [service_name]`

## 🔐 Security Considerations

### Network Security:
- Biometric sync runs on host network to access K20 Pro
- ERPNext API uses token-based authentication
- Database is isolated within Docker network

### Data Security:
- API credentials stored in environment variables
- Biometric data stays on K20 Pro device
- Only attendance timestamps are synced

### Access Control:
- ERPNext API user has minimal required permissions
- Container runs as non-root user
- Logs directory has restricted permissions

## 📈 Performance Optimization

### Sync Frequency:
- Default: 5 minutes (real-time feel)
- Adjust `PULL_FREQUENCY` in `.env` for different needs
- Lower values = more real-time, higher server load

### Resource Usage:
- Biometric sync service: ~50MB RAM
- Minimal CPU usage (only during sync)
- Network traffic: minimal (only new records)

### Scaling:
- Multiple K20 Pro devices: Add to `devices` array in config
- Multiple shifts: Configure in `shift_type_device_mapping`
- Large employee base: Consider increasing sync frequency

## 🔄 Backup & Recovery

### Important Data:
- ERPNext database (automatic Docker volume)
- Biometric sync configuration (`.env` file)
- Employee Checkin logs (ERPNext database)

### Backup Commands:
```bash
# Backup ERPNext data
docker-compose -f docker-compose.enhanced.yml exec db mysqldump -u root -padmin --all-databases > backup.sql

# Backup configuration
cp .env .env.backup
```

### Recovery:
```bash
# Restore from backup
./docker-biometric.sh clean
# Restore .env file
# Restart services
./docker-biometric.sh start
```

## 🎯 Next Steps After Setup

1. **Configure ERPNext HRMS**:
   - Create employees with matching Biometric IDs
   - Set up shift types and assignments
   - Enable auto attendance

2. **Test Integration**:
   - Have one employee punch in/out
   - Verify Employee Checkin records appear
   - Generate attendance and verify accuracy

3. **Production Deployment**:
   - Set up proper backup procedures
   - Configure monitoring alerts
   - Document employee ID mappings

4. **Advanced Features**:
   - Multiple device support
   - Custom attendance rules
   - Integration with payroll
   - Reporting and analytics

## 📞 Support

### Getting Help:
1. Check logs: `./docker-biometric.sh sync-logs`
2. Test connectivity: `./docker-biometric.sh test`
3. Monitor dashboard: `./monitor-biometric.sh`
4. Review ERPNext HRMS configuration

### Common Commands for Support:
```bash
# Full system status
./docker-biometric.sh status

# All logs
./docker-biometric.sh logs

# Test everything
./docker-biometric.sh test

# Restart if needed
./docker-biometric.sh restart
```

This Docker integration provides a complete, production-ready solution for syncing K20 Pro biometric data with ERPNext, all running in containers with proper monitoring and management tools.