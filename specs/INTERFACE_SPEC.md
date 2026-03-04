# INTERFACE_SPEC

## CLI Interface
- Command: `python -m src.main`
- Option: `--name <string>`
- Option: `--play`
- Output: `Hello <name>`
  - `--play` mode starts interactive terminal Tetris.

## Function Signatures
```python
def build_parser() -> argparse.ArgumentParser: ...
def run(name: str) -> str: ...
def main(argv: Sequence[str] | None = None) -> int: ...
```

## Example Contract
```json
{
  "command": "python -m src.main --name Tetris",
  "stdout": "Hello Tetris",
  "exit_code": 0
}
```

```json
{
  "command": "python -m src.main --play",
  "interactive": true,
  "controls": ["a", "d", "s", "w", "q"]
}
```
