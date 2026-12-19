# CodeGuard Development Guidelines

## Project Overview

CodeGuard is an AI-assisted code analysis system combining deterministic static analysis with machine learning. The project prioritizes software engineering fundamentals, reproducibility, and measurable results.

## Development Workflow

- Implement functionality incrementally.
- Do not implement future development stages unless explicitly requested.
- Explain architectural decisions and their tradeoffs.
- Identify opportunities for the developer to implement functionality independently.
- Avoid unrelated changes and unnecessary refactoring.
- Ask before introducing major dependencies or architectural changes.

## Code Standards

- Use Python type hints.
- Follow PEP 8 conventions.
- Use descriptive variable and function names.
- Keep modules focused on a single responsibility.
- Prefer simple implementations over unnecessary abstractions.
- Document nontrivial algorithms and design decisions.
- Use uv for dependency management.

## Testing

- Use pytest for automated testing.
- Write tests for new functionality.
- Include edge cases and failure scenarios.
- Run relevant tests before completing a task.
- Never modify tests merely to make an incorrect implementation pass.

## Machine Learning

- Establish deterministic baselines before introducing ML models.
- Separate training, inference, and evaluation logic.
- Prevent data leakage between training and evaluation datasets.
- Track model configurations and evaluation metrics.
- Never fabricate benchmarks or performance results.
- Avoid introducing AI frameworks without a clear technical justification.

## Security

- Never commit credentials, API keys, or environment secrets.
- Treat analyzed source code as untrusted input.
- Do not execute analyzed code outside an explicitly isolated environment.
- Avoid transmitting source code to external services without explicit approval.

## Documentation

- Keep the README consistent with implemented functionality.
- Clearly distinguish planned features from completed features.
- Document commands and configuration necessary to reproduce results.

## Learning Objectives

The developer is a computer science student building CodeGuard to gain practical experience in AI, machine learning, and backend software engineering.

Prioritize understanding and maintainability over development speed. Generated code should be understandable, explainable, and defensible in a technical interview.