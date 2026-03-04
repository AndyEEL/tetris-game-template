# TEST_SPEC

## Strategy
- Keep one smoke test always green.
- Add unit tests for pure game logic first.
- Add integration tests for end-to-end flow later.

## Minimum Tests
- `tests/test_smoke.py`
  - execute `python -m src.main`
  - assert exit code `0`
  - assert output contains `Hello Template`
- `tests/test_tetris_logic.py`
  - line clear behavior
  - collision validation
  - wall movement guard

## Execution
```bash
pytest -q
```
