# Common tasks (R16). Requires GNU make. On Windows, run the commands directly
# or use Git Bash / WSL.
PYTHON ?= python

.PHONY: install install-dev test lint run build clean

install:
	$(PYTHON) -m pip install -r requirements.txt

install-dev:
	$(PYTHON) -m pip install -e ".[dev]"

test:
	QT_QPA_PLATFORM=offscreen $(PYTHON) run_tests.py

lint:
	$(PYTHON) -m black --check .
	$(PYTHON) -m isort --check-only .
	$(PYTHON) -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

run:
	$(PYTHON) main.py

build:
	$(PYTHON) -m PyInstaller --onefile --windowed --name=tpt_millennium main.py

clean:
	rm -rf build dist *.spec
