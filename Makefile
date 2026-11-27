.PHONY: install test run clean

install:
	pip install -r requirements.txt

test:
	pytest tests/

clean:
	rm -rf __pycache__ src/config_translator/__pycache__ tests/__pycache__