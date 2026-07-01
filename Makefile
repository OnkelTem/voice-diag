.PHONY: dev clean lint

.venv:
	python3 -m venv .venv
	.venv/bin/pip install -e .

dev: .venv
	@echo "Run: source .venv/bin/activate"

clean:
	rm -rf .venv
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true

lint:
	.venv/bin/python3 -m py_compile voice_diag/*.py
	.venv/bin/python3 -m py_compile scripts/generate_sample.py
