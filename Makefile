.PHONY: test run clean

test:
	python3 -m pytest -v

run:
	./scripts/run_analysis.sh

clean:
	rm -rf reports/*.txt .pytest_cache __pycache__ */__pycache__
