.PHONY: install install-dev test verify lint clean help docker-build

help:
	@echo "SRU_OROCHI M3 Makefile"
	@echo ""
	@echo "Targets:"
	@echo "  install       Install package"
	@echo "  install-dev   Install package with dev dependencies"
	@echo "  test          Run tests"
	@echo "  verify        Run skeleton and security verification"
	@echo "  lint          Run linting checks"
	@echo "  clean         Remove build artifacts and cache"
	@echo "  docker-build  Build Docker image"
	@echo "  docker-check  Check Docker Compose configuration"

install:
	python -m pip install -e .

install-dev:
	python -m pip install -e ".[dev]"

test: install-dev
	python -m pytest tests/ -v

verify: install-dev
	python scripts/verify_m3_skeleton.py --root . --strict-source-authority
	python scripts/scan_m3_secrets.py --root .
	python scripts/collect_m3_evidence.py --root . --output evidence/

lint: install-dev
	python -m pytest tests/ -q
	@echo "✓ Basic checks passed"

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf build/ dist/ .pytest_cache/ .coverage htmlcov/

docker-build:
	docker compose build

docker-check:
	docker compose config
