.PHONY: install install-full test lint doctor serve web build

install:
	pip install -e .

install-full:
	pip install -e ".[full]"

test:
	python -m pytest -q

lint:
	python -m compileall -q plugforge

doctor:
	plugforge doctor

serve:
	plugforge serve --host 0.0.0.0 --port 8000

web:
	cd web && npm install && npm run dev

build:
	python -m build
