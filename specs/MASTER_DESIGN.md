# MASTER_DESIGN

## Project Goal
Build a Tetris game incrementally from a minimal Python CLI baseline.

## Principles
- Fast bootstrap and repeatable setup.
- Minimal default dependencies.
- Clear extension points for game loop and logic.
- Keep docs and code in sync.

## Initial Architecture
- `src/main.py`: CLI entry and startup wiring.
- `tests/test_smoke.py`: minimum runtime validation.
- `specs/`: source-of-truth project docs.

## Future Expansion
- Add game state model.
- Add board renderer and input handling.
- Add scoring and level progression.
