from log_analyzer.parser import parse_line


def test_parse_valid_line():
    line = "2025-11-03 09:15:42 [ERROR] synth: Timing violation on path clk_a"
    entry = parse_line(line)
    assert entry["timestamp"] == "2025-11-03 09:15:42"
    assert entry["level"] == "ERROR"
    assert entry["component"] == "synth"
    assert entry["message"] == "Timing violation on path clk_a"


def test_parse_warning_level():
    entry = parse_line("2025-11-03 09:15:10 [WARNING] sim: Slow test case")
    assert entry["level"] == "WARNING"


def test_parse_malformed_line_returns_none():
    assert parse_line("this is not a log line") is None


def test_parse_unknown_level_returns_none():
    assert parse_line("2025-11-03 09:15:10 [DEBUG] sim: hello") is None


def test_parse_empty_line_returns_none():
    assert parse_line("") is None
