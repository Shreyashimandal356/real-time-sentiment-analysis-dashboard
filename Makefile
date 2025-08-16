.PHONY: run format lint
run:
	python -m app.server
format:
	black app tests
lint:
	ruff check app tests || true
