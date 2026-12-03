"""Parse a single log line into a dictionary.

Expected line format:
    2025-11-03 09:15:42 [ERROR] synth: Timing violation on path clk_a -> reg_7
"""
import re

LEVELS = ("INFO", "WARNING", "ERROR", "FATAL")

LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>INFO|WARNING|ERROR|FATAL)\] "
    r"(?P<component>[\w.-]+): "
    r"(?P<message>.+)$"
)


def parse_line(line):
    """Return a dict with timestamp, level, component, message.

    Return None if the line does not match the expected format.
    """
    match = LOG_PATTERN.match(line.strip())
    if match is None:
        return None
    return match.groupdict()
