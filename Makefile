PYTHON ?= $(shell command -v python3.11 2>/dev/null || command -v python3.12 2>/dev/null || command -v python3)
VENV_PYTHON = .venv/bin/python
TARGET ?= starter

.PHONY: setup doctor kb test eval check-01 check-02 check-03 check-04 check-05

setup:
	@if [ -x $(VENV_PYTHON) ] && ! $(VENV_PYTHON) -c 'import sys; raise SystemExit(sys.version_info < (3, 11))'; then rm -rf .venv; fi
	$(PYTHON) -m venv .venv
	$(VENV_PYTHON) -m pip install --upgrade pip setuptools
	$(VENV_PYTHON) -m pip install -e '.[dev]'

doctor:
	$(VENV_PYTHON) scripts/doctor.py

kb:
	$(VENV_PYTHON) scripts/setup_kb.py

test:
	$(VENV_PYTHON) -m pytest -q

eval:
	$(VENV_PYTHON) scripts/run_eval.py

check-01:
	$(VENV_PYTHON) scripts/checkpoint.py 1 --target $(TARGET)

check-02:
	$(VENV_PYTHON) scripts/checkpoint.py 2 --target $(TARGET)

check-03:
	$(VENV_PYTHON) scripts/checkpoint.py 3 --target $(TARGET)

check-04:
	$(VENV_PYTHON) scripts/checkpoint.py 4 --target $(TARGET)

check-05:
	$(VENV_PYTHON) scripts/checkpoint.py 5 --target $(TARGET)
