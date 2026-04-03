# 🚀 DZAJTCPER - Quick Start Guide

## The Fastest Way to Get Started

### 1. Monitoring + Analysis + HTML Report in One Command
```bash
./run.sh quick --duration 30
```

**What happens:**
1. 🎯 Monitors TCP traffic for 30 seconds
2. 📊 Automatically analyzes collected data
3. 📈 Generates charts (timeline, connections, heatmap)
4. 📋 Creates a comprehensive HTML report with all data
5. 📊 Displays quick statistics

### 2. Where Can I Find the Results?

After running the command, check the following folder:
```
out/session_YYYYMMDD_HHMMSS/charts/
├── chart_*_timeline.png              # 📈 CWND changes over time chart
├── chart_*_connections.png           # 🔗 Connection analysis
├── chart_*_heatmap.png               # 🌡️ Activity heatmap
├── chart_*_timeline_interactive.html # 🎯 Interactive chart
└── tcp_analysis_*.html               # 📋 COMPREHENSIVE HTML REPORT
```

### 3. How to Open the HTML Report?

**In a browser:**
```bash
# Find the latest report
ls -t out/session_*/charts/tcp_analysis_*.html | head -1

# Open in a browser
firefox "$(ls -t out/session_*/charts/tcp_analysis_*.html | head -1)"
# or
google-chrome "$(ls -t out/session_*/charts/tcp_analysis_*.html | head -1)"
```

**On a server via SSH:**
```bash
# Copy the report locally
scp user@server:/path/to/dzajtcper/out/session_*/charts/tcp_analysis_*.html .

# Then open it locally
```

## 📋 What is Included in the HTML Report?

### Main Sections of the Report:

1. **📊 General Statistics**
   - Record count
   - Number of connections
   - Number of processes (PIDs)
   - Session duration

2. **📈 CWND Statistics**
   - Average CWND value
   - Min/Max CWND
   - Standard deviation
   - Median

3. **🔗 Connection Analysis**
   - Table of all connections
   - Per-connection statistics
   - Source/Destination breakdown

4. **📡 PID Analysis**
   - List of processes
   - Activity per process
   - Application performance

### Example Report Appearance:

```html
<!DOCTYPE html>
<html>
<head>
    <title>TCP CWND Analysis Report</title>
    <style>/* Professional CSS styling */</style>
</head>
<body>
    <div class="header">
        <h1>TCP CWND Analysis Report</h1>
        <p>Generated: 2025-09-11 15:39:34</p>
    </div>
    
    <div class="section">
        <h2>General Statistics</h2>
        <div class="metric">Total Records: <span class="value">661</span></div>
        <div class="metric">Unique Connections: <span class="value">4</span></div>
        <!-- ... more statistics ... -->
    </div>
    <!-- ... more sections ... -->
</body>
</html>
```

## 🎯 Usage Examples

### Quick Diagnosis of a Web Application
```bash
# Monitor the HTTP server during tests
./run.sh quick --duration 60

# Check the HTML report - it contains full analysis:
# - Number of HTTP connections
# - How CWND changes for each connection
# - Which processes are generating traffic
# - Activity heatmaps
```

### Debugging a Specific Application
```bash
# 1. Run quick analysis
./run.sh quick --duration 30

# 2. Then filter for the specific application
./run.sh analyze --pid $(pgrep nginx) --charts timeline connections

# 3. Generate a dedicated report for nginx
./run.sh report
```

### Monitoring During Load Tests
```bash
# Terminal 1: Start quick monitoring
./run.sh quick --duration 300  # 5 minutes

# Terminal 2: Run load tests
ab -n 1000 -c 10 http://localhost/
# or 
siege -c 20 -t 5m http://localhost/

# Result: Comprehensive HTML report with performance analysis under load
```

## 💡 Tips & Tricks

### 1. Automatically Opening the Report
```bash
# Add to ~/.bashrc or ~/.zshrc
alias tcpquick='./run.sh quick --duration 30 && firefox "$(ls -t out/session_*/charts/tcp_analysis_*.html | head -1)"'

# Then use:
tcpquick
```

### 2. Background Monitoring with Automatic Report
```bash
# Start background monitoring
./run.sh quick --duration 120 &

# Do your work...
curl http://example.com
wget https://files.com/bigfile.zip

# After 2 minutes, the HTML report will be ready automatically
```

### 3. Comparing Different Scenarios
```bash
# Scenario 1: Baseline (no load)
./run.sh quick --duration 30
mv out/session_$(date +%Y%m%d)_*/charts/tcp_analysis_*.html baseline_report.html

# Scenario 2: Under Load
./run.sh quick --duration 30  # Run tests concurrently
mv out/session_$(date +%Y%m%d)_*/charts/tcp_analysis_*.html load_test_report.html

# Compare reports side-by-side in your browser
```

## 🚀 Next Steps

After reviewing the HTML report:

1. **If you see issues** → Use filters to analyze specific connections:
   ```bash
   ./run.sh analyze --dport 443 --charts timeline connections
   ```

2. **If you need a longer analysis** → Extend the monitoring time:
   ```bash
   ./run.sh quick --duration 300  # 5 minutes
   ```

3. **If you need live monitoring** → Use live mode:
   ```bash
   ./run.sh live --duration 120
   ```

4. **If you want automated reports** → Set up scheduled monitoring:
   ```bash
   # Add to crontab hourly
   0 * * * * cd /path/to/dzajtcper && ./run.sh quick --duration 60
   ```

---

**🎯 Remember:** HTML reports contain all the data needed for a comprehensive analysis of TCP performance! A single `quick` command is enough to get a full picture of your network status.

**📋 Pro Tip:** HTML reports are self-contained - you can send them to colleagues, upload them to a server, or attach them to documentation. All data and styling are inside a single file!
