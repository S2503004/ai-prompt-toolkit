.PHONY: build test lint run package

build:
	docker build -t ai-prompt-toolkit:local .

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest -q --maxfail=1

lint:
	black --check .
	flake8 .

package:
	python -m zipfile -c ../ai-prompt-toolkit.zip .
