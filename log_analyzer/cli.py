"""Command line entry point.

Usage:
    python3 -m log_analyzer.cli <log_file_or_directory> [--output report.txt]
"""
import argparse
import sys
from pathlib import Path

from log_analyzer.analyzer import analyze_path
from log_analyzer.report import format_report


def build_parser():
    parser = argparse.ArgumentParser(
        description="Analyze build/tool log files and print a summary report."
    )
    parser.add_argument("path", help="A .log file or a directory of .log files")
    parser.add_argument("--output", help="Optional file to save the report to")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        summary = analyze_path(args.path)
    except FileNotFoundError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    report = format_report(summary)
    print(report, end="")

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(report, encoding="utf-8")
        print(f"Report saved to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
