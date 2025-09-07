.PHONY: setup run test artifacts

setup:
	pip install -r requirements.txt

run:
	python src/mini_scout.py
	python src/mini_forecast.py

test:
	pytest -q

artifacts:
	mkdir -p artifacts
	python src/mini_scout.py
	python src/mini_forecast.py