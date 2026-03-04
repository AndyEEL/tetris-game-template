"""CLI entry point for the Tetris game template."""

from __future__ import annotations

import argparse
from typing import Sequence

from src.tetris import run_terminal_game


def build_parser() -> argparse.ArgumentParser:
    """Build argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        prog="python -m src.main",
        description="Tetris game project bootstrap CLI.",
    )
    parser.add_argument(
        "--name",
        default="Template",
        help="Name to include in startup message.",
    )
    parser.add_argument(
        "--play",
        action="store_true",
        help="Start minimal terminal-playable Tetris.",
    )
    return parser


def run(name: str) -> str:
    """Core function, designed for easy future extension."""
    message = f"Hello {name}"
    print(message)
    return message


def main(argv: Sequence[str] | None = None) -> int:
    """Program entry point."""
    args = build_parser().parse_args(argv)
    if args.play:
        run_terminal_game()
        return 0
    run(args.name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
