"""Unit tests for minimal Tetris game logic."""

from __future__ import annotations

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.tetris import GameState, Piece, can_place, clear_full_rows, make_empty_board, try_move


def test_clear_full_rows_removes_complete_lines() -> None:
    board = make_empty_board(width=4, height=4)
    board[1] = ["X", "X", "X", "X"]
    board[3] = ["Y", "Y", "Y", "Y"]

    removed = clear_full_rows(board)

    assert removed == 2
    assert board[0] == [" ", " ", " ", " "]
    assert board[1] == [" ", " ", " ", " "]


def test_can_place_rejects_collision() -> None:
    board = make_empty_board()
    board[0][4] = "X"
    piece = Piece(kind="O", rotation=0, x=3, y=0)

    assert not can_place(board, piece)


def test_try_move_respects_left_wall() -> None:
    state = GameState(board=make_empty_board(), current=Piece(kind="I", rotation=0, x=0, y=0))

    assert not try_move(state, -1, 0)
    assert try_move(state, 1, 0)
