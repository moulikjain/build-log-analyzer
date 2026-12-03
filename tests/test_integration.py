"""Integration test: run the whole tool the way a user would."""
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_LOGS = PROJECT_ROOT / "sample_logs"


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "log_analyzer.cli", *args],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )


def test_full_run_on_sample_logs(tmp_path):
    output_file = tmp_path / "report.txt"
    result = run_cli(str(SAMPLE_LOGS), "--output", str(output_file))
    assert result.returncode == 0
    assert "BUILD LOG ANALYSIS REPORT" in result.stdout
    assert "Files analyzed     : 3" in result.stdout
    assert output_file.exists()
    assert "Timing violation" in output_file.read_text(encoding="utf-8")


def test_cli_fails_cleanly_on_missing_path():
    result = run_cli("no_such_folder")
    assert result.returncode == 1
    assert "Path not found" in result.stderr
