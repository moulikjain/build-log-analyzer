#!/usr/bin/env bash
# Run the log analyzer on a folder of logs and save the report.
# Usage: ./scripts/run_analysis.sh [log_directory] [report_file]

set -euo pipefail

LOG_DIR="${1:-sample_logs}"
REPORT_FILE="${2:-reports/summary.txt}"

if ! command -v python3 >/dev/null 2>&1; then
    echo "Error: python3 is not installed." >&2
    exit 1
fi

if [ ! -d "$LOG_DIR" ]; then
    echo "Error: log directory '$LOG_DIR' not found." >&2
    exit 1
fi

LOG_COUNT=$(find "$LOG_DIR" -maxdepth 1 -name "*.log" | wc -l)
if [ "$LOG_COUNT" -eq 0 ]; then
    echo "Error: no .log files in '$LOG_DIR'." >&2
    exit 1
fi

echo "Analyzing $LOG_COUNT log file(s) in $LOG_DIR ..."
python3 -m log_analyzer.cli "$LOG_DIR" --output "$REPORT_FILE"
