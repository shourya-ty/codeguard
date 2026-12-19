# CodeGuard

CodeGuard is a planned AI-assisted software testing system combining deterministic
static analysis, mutation testing, LLM-based test generation, and machine
learning-based test ranking.

## Development status

Day 1 establishes the development environment, package layout, and import smoke
tests. All analysis, mutation, generation, execution, ranking, and evaluation
functionality remains unimplemented. No AI frameworks or external services are
required at this stage.

## Development environment

- Python 3.12, selected by `.python-version` (package minimum: Python 3.12).
- uv for environment, dependency, and build management.
- Pytest for automated testing.
- Ruff for linting, import sorting, and formatting.

With uv installed, clone the repository and install the locked dependencies:

```bash
git clone https://github.com/shourya-ty/codeguard.git
cd codeguard
uv sync --locked
```

`uv sync` creates `.venv`, installs CodeGuard in editable mode, and includes the
`dev` dependency group by default. Keep `uv.lock` committed for reproducible
dependency versions. No manual virtual environment activation is needed.

Verify the environment from the repository root:

```bash
uv --version
uv run --locked python --version
uv run --locked pytest --version
uv run --locked ruff --version
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Apply formatting with `uv run ruff format .`. Add development dependencies with
`uv add --dev <package>` when needed.

## Repository layout

```text
src/codeguard/
    __init__.py
    analysis/       # Planned deterministic static analysis
    mutation/       # Planned mutation creation and orchestration
    generation/     # Planned LLM-based test generation
    execution/      # Planned isolated test execution
    ranking/        # Planned test ranking
    evaluation/     # Planned metrics and evaluation
tests/
    test_package.py # Import smoke tests for the installed package
    analysis/
    mutation/
    generation/
    execution/
    ranking/
    evaluation/
```

The `src` layout makes tests import the installed package, helping catch packaging
mistakes. Test directories mirror the source packages; `.gitkeep` files retain
empty directories in Git. Pytest uses importlib mode so test files in different
directories can share names without requiring test packages.

Implement the first deterministic analysis module and its corresponding tests in
`src/codeguard/analysis/` and `tests/analysis/`. Establish that baseline before
adding ML models. Treat analyzed code as untrusted input; future execution work
must use an explicitly isolated environment.
