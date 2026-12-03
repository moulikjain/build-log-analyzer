from log_analyzer.analyzer import analyze_lines, new_summary
from log_analyzer.report import format_report


def test_report_contains_expected_sections():
    summary = new_summary()
    analyze_lines(["2025-11-03 09:00:00 [ERROR] synth: bad"], summary)
    report = format_report(summary)
    assert "Lines by level" in report
    assert "synth" in report
    assert "1 x bad" in report


def test_report_with_no_errors_says_none():
    summary = new_summary()
    analyze_lines(["2025-11-03 09:00:00 [INFO] synth: ok"], summary)
    report = format_report(summary)
    assert "none" in report
