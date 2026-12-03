import pytest

from log_analyzer.analyzer import (
    analyze_file,
    analyze_lines,
    analyze_path,
    find_log_files,
    new_summary,
)


def write_log(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def test_counts_levels(tmp_path):
    path = write_log(
        tmp_path,
        "a.log",
        "2025-11-03 09:00:00 [INFO] synth: start\n"
        "2025-11-03 09:00:01 [WARNING] synth: careful\n"
        "2025-11-03 09:00:02 [ERROR] synth: bad thing\n",
    )
    summary = analyze_file(path)
    assert summary["levels"]["INFO"] == 1
    assert summary["levels"]["WARNING"] == 1
    assert summary["levels"]["ERROR"] == 1
    assert summary["total_lines"] == 3


def test_errors_grouped_by_component(tmp_path):
    path = write_log(
        tmp_path,
        "a.log",
        "2025-11-03 09:00:00 [ERROR] synth: x\n"
        "2025-11-03 09:00:01 [ERROR] synth: y\n"
        "2025-11-03 09:00:02 [FATAL] sim: z\n",
    )
    summary = analyze_file(path)
    assert summary["errors_by_component"]["synth"] == 2
    assert summary["errors_by_component"]["sim"] == 1


def test_repeated_messages_are_counted(tmp_path):
    path = write_log(
        tmp_path,
        "a.log",
        "2025-11-03 09:00:00 [ERROR] synth: same problem\n"
        "2025-11-03 09:00:01 [ERROR] synth: same problem\n",
    )
    summary = analyze_file(path)
    assert summary["top_messages"]["same problem"] == 2


def test_malformed_and_blank_lines(tmp_path):
    path = write_log(
        tmp_path,
        "a.log",
        "garbage line\n\n2025-11-03 09:00:00 [INFO] synth: ok\n",
    )
    summary = analyze_file(path)
    assert summary["malformed_lines"] == 1
    assert summary["total_lines"] == 2  # blank line is skipped


def test_empty_file(tmp_path):
    path = write_log(tmp_path, "empty.log", "")
    summary = analyze_file(path)
    assert summary["total_lines"] == 0
    assert summary["files"] == 1


def test_directory_only_reads_log_files(tmp_path):
    write_log(tmp_path, "a.log", "2025-11-03 09:00:00 [INFO] synth: ok\n")
    write_log(tmp_path, "b.log", "2025-11-03 09:00:00 [INFO] sim: ok\n")
    write_log(tmp_path, "notes.txt", "2025-11-03 09:00:00 [ERROR] sim: ignored\n")
    summary = analyze_path(tmp_path)
    assert summary["files"] == 2
    assert summary["levels"]["ERROR"] == 0


def test_missing_path_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        find_log_files(tmp_path / "does_not_exist")


def test_analyze_lines_accepts_a_list():
    summary = new_summary()
    analyze_lines(["2025-11-03 09:00:00 [INFO] synth: ok"], summary)
    assert summary["levels"]["INFO"] == 1
