VENV_DIR = .venv

.PHONY: setup run

setup:
	uv venv $(VENV_DIR)
	uv pip install -r requirements.txt

run:
	@if [ ! -d "$(VENV_DIR)" ]; then \
		echo "Virtual environment not found. Please run 'make setup' first."; \
		exit 1; \
	fi
	. $(VENV_DIR)/bin/activate && python3 dashboard.py
