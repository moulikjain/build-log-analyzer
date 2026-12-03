# Build Log Analyzer

A small Python tool that reads build / tool log files (synthesis, simulation, design-rule checks),
counts INFO / WARNING / ERROR / FATAL messages, groups errors by tool, and prints a summary report.
A Bash script automates the run, and pytest covers the code.

## Project structure

```
log_analyzer/
  parser.py     # parses ONE log line into a dictionary
  analyzer.py   # reads files and builds the summary counts
  report.py     # formats the summary as a text report
  cli.py        # command line entry point
scripts/run_analysis.sh   # Bash automation (checks inputs, runs the tool)
tests/                    # pytest: unit tests + one integration test
sample_logs/              # example logs to try it on
Makefile                  # make test / make run / make clean
```

## Log format

```
2025-11-03 09:15:42 [ERROR] synth: Timing violation on path clk_a -> reg_7
```
`timestamp [LEVEL] component: message`. Lines that do not match are counted as "malformed" and skipped.

## Setup (Linux / macOS)

```bash
pip install -r requirements.txt     # installs pytest
```

## Usage

```bash
make test                                         # run all tests
make run                                          # analyze sample_logs/, save reports/summary.txt
./scripts/run_analysis.sh my_logs/ out/report.txt # your own folder and report path
python3 -m log_analyzer.cli sample_logs/          # call the Python tool directly
```

## Sample output

```
BUILD LOG ANALYSIS REPORT
Files analyzed     : 3
Total log lines    : 20
Malformed lines    : 1

Lines by level:
  INFO     8
  WARNING  4
  ERROR    6
  FATAL    1

Errors by component (ERROR + FATAL):
  sim          3
  synth        3
  drc          1
```

## Testing

17 pytest tests: parser (valid, malformed, unknown level, empty), analyzer (level counts,
grouping, blank/malformed lines, empty file, directory filtering, missing path), report
formatting, and an integration test that runs the full command line tool end to end.

## Design choices

- Python standard library only (no extra dependencies besides pytest).
- Parsing, analysis, reporting and CLI are separate modules, so each can be tested alone.
- Bad input never crashes the tool: malformed lines are counted, missing paths exit with code 1.
