"""Read log files and build a summary of what happened."""
from collections import Counter
from pathlib import Path

from log_analyzer.parser import LEVELS, parse_line


def new_summary():
    """Create an empty summary."""
    return {
        "files": 0,
        "total_lines": 0,
        "malformed_lines": 0,
        "levels": Counter({level: 0 for level in LEVELS}),
        "errors_by_component": Counter(),
        "top_messages": Counter(),
    }


def analyze_lines(lines, summary):
    """Update the summary using an iterable of log lines."""
    for line in lines:
        if not line.strip():
            continue  # skip blank lines
        summary["total_lines"] += 1
        entry = parse_line(line)
        if entry is None:
            summary["malformed_lines"] += 1
            continue
        summary["levels"][entry["level"]] += 1
        if entry["level"] in ("ERROR", "FATAL"):
            summary["errors_by_component"][entry["component"]] += 1
            summary["top_messages"][entry["message"]] += 1
    return summary


def analyze_file(path, summary=None):
    """Analyze one log file and return the (updated) summary."""
    if summary is None:
        summary = new_summary()
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        analyze_lines(handle, summary)
    summary["files"] += 1
    return summary


def find_log_files(path):
    """Return a sorted list of .log files for a file or a directory path."""
    path = Path(path)
    if path.is_file():
        return [path]
    if path.is_dir():
        return sorted(path.glob("*.log"))
    raise FileNotFoundError(f"Path not found: {path}")


def analyze_path(path):
    """Analyze a single log file, or every .log file in a directory."""
    summary = new_summary()
    for log_file in find_log_files(path):
        analyze_file(log_file, summary)
    return summary
