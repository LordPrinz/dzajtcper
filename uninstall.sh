#!/bin/bash
# uninstall.sh - Remove DZAJTCPER Python environment and generated data
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== DZAJTCPER Uninstall ==="
echo ""

# Remove virtual environment
if [ -d "venv" ]; then
    echo "Removing Python virtual environment..."
    rm -rf venv
    echo "  ✅ venv removed"
else
    echo "  ℹ️  No virtual environment found."
fi

# Optionally clean generated output
if [ -d "out" ]; then
    read -p "Remove generated output data (out/)? [y/N] " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf out
        echo "  ✅ out/ removed"
    else
        echo "  ℹ️  out/ kept"
    fi
fi

# Clean any stray CSV logs in project root
STRAY_CSV=$(find "$SCRIPT_DIR" -maxdepth 1 -name "cwnd_log*.csv" 2>/dev/null)
if [ -n "$STRAY_CSV" ]; then
    echo "Removing stray CSV log files in project root..."
    rm -f "$SCRIPT_DIR"/cwnd_log*.csv
    echo "  ✅ stray CSVs removed"
fi

echo ""
echo "✅ Uninstallation complete!"
echo ""
echo "Note: System packages (bpfcc-tools, python3-bpfcc, etc.) were NOT removed."
echo "To remove them, use your package manager manually."
