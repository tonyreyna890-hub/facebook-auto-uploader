# Makefile for Facebook Auto Uploader

.PHONY: help install install-dev test lint format clean run

help:
	@echo "Facebook Auto Uploader - Available commands:"
	@echo "  make install       - Install dependencies"
	@echo "  make install-dev   - Install development dependencies"
	@echo "  make test          - Run tests with coverage"
	@echo "  make lint          - Run linters (flake8)"
	@echo "  make format        - Format code with black"
	@echo "  make type-check    - Type checking with mypy"
	@echo "  make clean         - Remove generated files"
	@echo "  make run           - Run the application"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt -r requirements-dev.txt

test:
	pytest tests/ -v --cov=facebook_uploader

test-watch:
	pytest tests/ -v --cov=facebook_uploader --watch

lint:
	flake8 facebook_uploader tests --max-line-length=120

format:
	black facebook_uploader tests --line-length=120

type-check:
	mypy facebook_uploader --ignore-missing-imports

clean:
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -delete
	find . -type d -name '.pytest_cache' -delete
	find . -type d -name '.mypy_cache' -delete
	find . -type d -name 'build' -delete
	find . -type d -name 'dist' -delete
	find . -type d -name '*.egg-info' -delete

run:
	python -m facebook_uploader.main
