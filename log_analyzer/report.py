"""Turn a summary into a readable text report."""

TOP_N = 5


def format_report(summary):
    """Return the report as a string."""
    lines = []
    lines.append("=" * 50)
    lines.append("BUILD LOG ANALYSIS REPORT")
    lines.append("=" * 50)
    lines.append(f"Files analyzed     : {summary['files']}")
    lines.append(f"Total log lines    : {summary['total_lines']}")
    lines.append(f"Malformed lines    : {summary['malformed_lines']}")
    lines.append("")
    lines.append("Lines by level:")
    for level, count in summary["levels"].items():
        lines.append(f"  {level:<8} {count}")
    lines.append("")
    lines.append("Errors by component (ERROR + FATAL):")
    if summary["errors_by_component"]:
        for component, count in summary["errors_by_component"].most_common():
            lines.append(f"  {component:<12} {count}")
    else:
        lines.append("  none")
    lines.append("")
    lines.append(f"Top {TOP_N} error messages:")
    if summary["top_messages"]:
        for message, count in summary["top_messages"].most_common(TOP_N):
            lines.append(f"  {count} x {message}")
    else:
        lines.append("  none")
    lines.append("=" * 50)
    return "\n".join(lines) + "\n"
