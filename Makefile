.PHONY: install test clean run
install:
	pip install -e .
test:
	python -m pytest tests/ -v || python -m unittest discover tests/
clean:
	rm -rf build/ dist/ *.egg-info __pycache__
	find . -name "*.pyc" -delete
run:
	python -m src.cli
