# SwarmAI Ecosystem - Makefile

.PHONY: setup install test run clean

setup:
	@echo "Setting up environment..."
	python3 -m venv venv
	@echo "✅ Virtual environment created"

install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt
	@echo "✅ Dependencies installed"

test:
	@echo "Running tests..."
	pytest tests/ -v
	@echo "✅ Tests complete"

run:
	@echo "Starting orchestrator..."
	python -m core.swarm_director --consent --mode dryrun

api:
	@echo "Starting API server..."
	uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	@echo "✅ Cleanup complete"
