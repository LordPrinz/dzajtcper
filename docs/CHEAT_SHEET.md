# TCP CWND Monitor - Cheat Sheet

## 🚀 ESSENTIAL COMMANDS

### Quick Start (Recommended)
```bash
./run.sh monitor --duration 30      # Monitor for 30s (auto-sudo)
./run.sh analyze                    # Analyze the latest session
```

### Quick Mode (monitoring + analysis + HTML report in one command)
```bash
./run.sh quick --duration 30       # Monitor + analysis + charts + HTML report
```

### Analyzing Previous Sessions
```bash
./run.sh list                       # List all sessions
./run.sh analyze session_20250911_143025  # Specific session
```

## 📋 MAIN COMMANDS

| Command | Description | Example |
|---------|-------------|---------|
| `monitor` | 🎯 eBPF monitoring | `./run.sh monitor --duration 60` |
| `analyze` | 📊 Data analysis | `./run.sh analyze --dport 443` |
| `live` | 📺 Live monitoring | `./run.sh live --duration 60` |
| `quick` | ⚡ Monitor + analysis + HTML report | `./run.sh quick --duration 30` |
| `report` | 📄 Comprehensive report | `./run.sh report` |
| `list` | 📋 List of sessions | `./run.sh list` |
| `clean` | 🧹 Remove empty sessions | `./run.sh clean` |

## 🔧 FILTERING OPTIONS

### Basic Filters
```bash
# By process (PID)
./run.sh analyze --pid 1234

# By destination port (e.g., HTTPS)
./run.sh analyze --dport 443

# By source port (e.g., SSH)
./run.sh analyze --sport 22

# By IP address
./run.sh analyze --saddr 192.168.1.100
./run.sh analyze --daddr 10.0.0.1

# By CWND range
./run.sh analyze --cwnd-min 10 --cwnd-max 100
```

### Complex Filters
```bash
# HTTPS with high CWND
./run.sh analyze --dport 443 --cwnd-min 50

# SSH from a specific IP
./run.sh analyze --sport 22 --saddr 192.168.1.*

# Specific process with selected charts
./run.sh analyze --pid 1234 --charts timeline connections
```

## 📊 CHART TYPES

| Type | Description | Usage |
|-----|------|--------|
| `timeline` | 📈 CWND evolution over time | Main performance chart |
| `connections` | 🔗 Connection analysis | Comparison of connections |
| `heatmap` | 🌡️ Activity intensity map | Pattern identification |
| `overview` | 📋 Statistics | Quick overview |

### Chart Examples
```bash
# Single chart
./run.sh analyze --charts timeline

# Selected charts
./run.sh analyze --charts timeline connections

# All charts (default)
./run.sh analyze
```

## 📄 REPORTS

### Comprehensive Reports
```bash
# Main HTML report (with charts)
./run.sh report

# Report from a specific session
./run.sh report session_20250911_143025

# Report with a custom name
./run.sh report session_20250911_143025 my_analysis.html
```

## 🎯 TYPICAL SCENARIOS

### 1. Quick Problem Diagnosis with HTML Report
```bash
./run.sh quick --duration 30
# Check out/session_*/charts/ for charts and HTML report
```

### 2. Web Server Analysis
```bash
# Monitor during load tests
./run.sh monitor --duration 300
./run.sh analyze --dport 80 --charts timeline connections
./run.sh report
```

### 3. Debugging a Specific Application
```bash
# Find application PID
pgrep nginx

# Monitor only this application
./run.sh quick --duration 60
./run.sh analyze --pid 1234 --charts timeline connections
```

### 4. SSH Connection Analysis
```bash
./run.sh monitor --duration 120
./run.sh analyze --sport 22 --charts heatmap connections
```

### 5. Database Analysis
```bash
./run.sh monitor --duration 180
./run.sh analyze --dport 3306  # MySQL
./run.sh analyze --dport 5432  # PostgreSQL
./run.sh report                # Comprehensive analysis
```

### 6. Live Monitoring During Tests
```bash
# Terminal 1: Live monitoring
./run.sh live

# Terminal 2: Run application tests
curl -o /dev/null http://your-server.com/large-file
```

## 🔍 INTERPRETATION OF RESULTS

### CWND Values
- **1-10**: 🟡 Connection start / after packet loss
- **10-50**: 🟢 Normal operation
- **50-200**: 🔵 Optimal utilization
- **>200**: 🚀 Very fast connections

### Chart Patterns
- **Sawtooth increases**: ✅ Cubic TCP in action
- **Sudden drops**: ⚠️ Packet loss
- **Flat lines**: 📊 Throughput limits
- **Fast oscillations**: ⚡ Active flow control

### Chart and Report Files
- `*_timeline.png`: 📈 Main evolution over time chart
- `*_connections.png`: 🔗 Per-connection analysis
- `*_heatmap.png`: 🌡️ Activity intensity map
- `*_timeline_interactive.html`: 🎯 Interactive chart (open in browser)
- `tcp_analysis_*.html`: 📋 Comprehensive HTML report with all data

## ⚠️ COMMON ISSUES AND SOLUTIONS

### Problem: "Permission denied"
```bash
# ❌ Error: Conflicting permissions
# ✅ Solution: run.sh automatically handles permissions
./run.sh monitor --duration 30   # Handles sudo automatically
./run.sh analyze                 # Handles file permissions automatically
```

### Problem: "No module named 'pandas'"
```bash
# ✅ Re-run the install script (recreates venv with all dependencies)
./install.sh
```

### Problem: "No data collected"
```bash
# ✅ Check active TCP connections
ss -tuln
netstat -tlnp

# ✅ Use a longer monitoring duration
./run.sh monitor --duration 120

# ✅ Generate network traffic
curl http://example.com &
```

### Problem: Empty Session Folders
```bash
# ✅ Clean up empty sessions
./run.sh clean

# ✅ Check if monitoring collected data
./run.sh list
```

### Problem: No Charts Generated
```bash
# ✅ Check if analysis is working
./run.sh analyze --charts timeline

# ✅ Check sessions
./run.sh list
```

### Problem: Filters Return 0 Results
```bash
# ✅ Check available data first
./run.sh list

# ✅ Check without filters first
./run.sh analyze
```

## 🛠️ DEBUG COMMANDS

### Checking Data
```bash
# Session list
./run.sh list

# Analysis without filters
./run.sh analyze

# Comprehensive debug report
./run.sh report
```

## 💡 PERFORMANCE TIPS

### Monitoring Duration
- **Quick diagnosis**: 15-30 seconds
- **Performance analysis**: 2-5 minutes
- **Long-term analysis**: 10+ minutes
- **Load tests**: Entire duration of the test

### Data Management
- **Large datasets**: Use filters to focus the analysis
- **Many sessions**: Regularly clean empty sessions (`--clean`)
- **Live monitoring**: Monitor during active network traffic
- **Reports**: Use HTML for detailed analysis, TXT for quick review

### Optimization
```bash
# Quick analysis with timelines only
./run.sh analyze --charts timeline

# Focus on specific traffic
./run.sh analyze --dport 443 --charts connections

# Analyze the latest session
./run.sh analyze  # Automatically defaults to latest

# Comprehensive report
./run.sh report
```

## 📁 SESSION STRUCTURE

```
out/session_20250911_143025/
├── cwnd_log.csv                         # 📊 Raw TCP data
├── charts/                              # 📁 Quick analysis results
│   ├── chart_20250911_143225_timeline.png      # 📈 Timeline chart
│   ├── chart_20250911_143225_connections.png   # 🔗 Connection analysis
│   ├── chart_20250911_143225_heatmap.png       # 🌡️ Heatmap
│   ├── chart_20250911_143225_timeline_interactive.html  # 🎯 Interactive
│   └── tcp_analysis_20250911_143225.html       # 📋 Comprehensive HTML report
├── analysis_20250911_145030/           # 📁 Additional analysis
│   ├── chart_20250911_145030_timeline.png      # 📈 Filtered analysis
│   └── chart_20250911_145030_connections.png   # 🔗 Filtered analysis
```

**Each analysis has its own timestamp, so you can track the history of different analyses of the same session!**

---

**TL;DR**:
- Monitor: `./run.sh monitor --duration 30`
- Analyze: `./run.sh analyze --dport 443`
- All-in-one + HTML: `./run.sh quick --duration 30`
- Report: `./run.sh report`

**💡 Pro tip**: Use `./run.sh list` to see all available sessions! HTML reports can be found in the `charts/` folder of each session! 🎯
