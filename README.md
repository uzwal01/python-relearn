# python-relearn

Week 1: Python fundamentals refresher for ML Engineering track.

## Structure
- `src/` — production code (type-hinted, tested)
- `tests/` — pytest suite
- `SESSION_LOG.md` — daily progress log

## Setup
  ```bash
  uv sync --dev  # or: pip install -e ".[dev]"

### Quality Gates

ruff check src tests
mypy src tests
pytest

### Daily Log

See SESSION_LOG.md
