# tetris-game-template

`tetris-game-template` is a minimal Python CLI starter for building a Tetris project quickly with repeatable structure, `requirements.txt` dependencies, and spec-driven documentation in `specs/`.

This repository now includes a minimal terminal-playable Tetris mode (`--play`) for iterative development.

## Quick Start

```bash
# 1) Clone template and move in
git clone <TEMPLATE_REPO_URL> my-tetris-project
cd my-tetris-project

# 2) Optional: rename local folder
cd ..
mv my-tetris-project awesome-tetris
cd awesome-tetris

# 3) Connect to your own remote repository
git remote remove origin
git remote add origin <NEW_REPO_URL>

# 4) Create and activate venv
python -m venv .venv
source .venv/bin/activate

# 5) Install dependencies
pip install -r requirements.txt

# 6) Run app
python -m src.main

# 6-1) Start minimal playable Tetris
python -m src.main --play

# 7) Run tests
pytest -q
```
