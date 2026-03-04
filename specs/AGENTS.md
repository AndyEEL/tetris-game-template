# AGENTS

## Purpose
Rules for AI/code agents editing this repository.

## Editing Rules
- Break changes into small, reviewable commits.
- Summarize what changed and why.
- Prefer test-first or test-with-change workflow.
- Avoid unrelated refactors while implementing a task.
- Do not add dependencies without clear need.

## Quality Rules
- Keep modules and functions small.
- Preserve CLI behavior unless spec says otherwise.
- Update specs when interface or behavior changes.

## Verification
- Run `pytest -q` before finishing.
- Run `python -m src.main` as smoke execution.
