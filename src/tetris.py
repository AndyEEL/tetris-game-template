"""Minimal terminal-playable Tetris implementation."""

from __future__ import annotations

from dataclasses import dataclass, field
import random
from typing import Callable

BOARD_WIDTH = 10
BOARD_HEIGHT = 20
Board = list[list[str]]

# Each piece is a list of rotations, and each rotation is 4 block offsets.
SHAPES: dict[str, list[list[tuple[int, int]]]] = {
    "I": [
        [(0, 1), (1, 1), (2, 1), (3, 1)],
        [(2, 0), (2, 1), (2, 2), (2, 3)],
    ],
    "O": [
        [(1, 0), (2, 0), (1, 1), (2, 1)],
    ],
    "T": [
        [(1, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (1, 1), (2, 1), (1, 2)],
        [(0, 1), (1, 1), (2, 1), (1, 2)],
        [(1, 0), (0, 1), (1, 1), (1, 2)],
    ],
    "S": [
        [(1, 0), (2, 0), (0, 1), (1, 1)],
        [(1, 0), (1, 1), (2, 1), (2, 2)],
    ],
    "Z": [
        [(0, 0), (1, 0), (1, 1), (2, 1)],
        [(2, 0), (1, 1), (2, 1), (1, 2)],
    ],
    "J": [
        [(0, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (2, 0), (1, 1), (1, 2)],
        [(0, 1), (1, 1), (2, 1), (2, 2)],
        [(1, 0), (1, 1), (0, 2), (1, 2)],
    ],
    "L": [
        [(2, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (1, 1), (1, 2), (2, 2)],
        [(0, 1), (1, 1), (2, 1), (0, 2)],
        [(0, 0), (1, 0), (1, 1), (1, 2)],
    ],
}


@dataclass
class Piece:
    kind: str
    rotation: int
    x: int
    y: int


@dataclass
class GameState:
    board: Board
    current: Piece
    score: int = 0
    lines_cleared: int = 0
    game_over: bool = False
    rng: random.Random = field(default_factory=random.Random)


def make_empty_board(width: int = BOARD_WIDTH, height: int = BOARD_HEIGHT) -> Board:
    return [[" " for _ in range(width)] for _ in range(height)]


def piece_cells(piece: Piece) -> list[tuple[int, int]]:
    rotations = SHAPES[piece.kind]
    return rotations[piece.rotation % len(rotations)]


def can_place(board: Board, piece: Piece) -> bool:
    height = len(board)
    width = len(board[0])
    for dx, dy in piece_cells(piece):
        x = piece.x + dx
        y = piece.y + dy
        if x < 0 or x >= width or y < 0 or y >= height:
            return False
        if board[y][x] != " ":
            return False
    return True


def try_move(state: GameState, dx: int, dy: int) -> bool:
    moved = Piece(
        kind=state.current.kind,
        rotation=state.current.rotation,
        x=state.current.x + dx,
        y=state.current.y + dy,
    )
    if can_place(state.board, moved):
        state.current = moved
        return True
    return False


def try_rotate(state: GameState) -> bool:
    rotated = Piece(
        kind=state.current.kind,
        rotation=state.current.rotation + 1,
        x=state.current.x,
        y=state.current.y,
    )
    if can_place(state.board, rotated):
        state.current = rotated
        return True
    return False


def lock_current_piece(state: GameState) -> None:
    for dx, dy in piece_cells(state.current):
        x = state.current.x + dx
        y = state.current.y + dy
        state.board[y][x] = state.current.kind


def clear_full_rows(board: Board) -> int:
    width = len(board[0])
    kept_rows = [row for row in board if any(cell == " " for cell in row)]
    removed = len(board) - len(kept_rows)
    for _ in range(removed):
        kept_rows.insert(0, [" " for _ in range(width)])
    board[:] = kept_rows
    return removed


def spawn_piece(state: GameState) -> None:
    kind = state.rng.choice(list(SHAPES.keys()))
    spawn = Piece(kind=kind, rotation=0, x=3, y=0)
    if can_place(state.board, spawn):
        state.current = spawn
    else:
        state.game_over = True


def new_game(rng: random.Random | None = None) -> GameState:
    rng_obj = rng or random.Random()
    state = GameState(
        board=make_empty_board(),
        current=Piece(kind="O", rotation=0, x=3, y=0),
        rng=rng_obj,
    )
    spawn_piece(state)
    return state


def step_turn(state: GameState, command: str) -> None:
    if state.game_over:
        return

    cmd = command.strip().lower()[:1] if command else ""
    if cmd == "q":
        state.game_over = True
        return
    if cmd == "a":
        try_move(state, -1, 0)
    elif cmd == "d":
        try_move(state, 1, 0)
    elif cmd == "s":
        try_move(state, 0, 1)
    elif cmd == "w":
        try_rotate(state)

    if not try_move(state, 0, 1):
        lock_current_piece(state)
        cleared = clear_full_rows(state.board)
        state.lines_cleared += cleared
        if cleared > 0:
            state.score += cleared * cleared * 100
        spawn_piece(state)


def render(state: GameState) -> str:
    board = [row[:] for row in state.board]
    height = len(board)
    width = len(board[0])

    for dx, dy in piece_cells(state.current):
        x = state.current.x + dx
        y = state.current.y + dy
        if 0 <= x < width and 0 <= y < height:
            board[y][x] = "@"

    lines = [
        f"Score: {state.score}  Lines: {state.lines_cleared}",
        "+" + ("-" * width) + "+",
    ]
    for row in board:
        lines.append("|" + "".join(cell if cell != " " else "." for cell in row) + "|")
    lines.append("+" + ("-" * width) + "+")
    lines.append("Controls: a left, d right, s down, w rotate, q quit, Enter wait")
    return "\n".join(lines)


def run_terminal_game(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
    rng: random.Random | None = None,
) -> None:
    state = new_game(rng=rng)
    while not state.game_over:
        output_fn("\033[H\033[J" + render(state))
        try:
            command = input_fn("Move> ")
        except (EOFError, KeyboardInterrupt):
            command = "q"
        step_turn(state, command)

    output_fn("\033[H\033[J" + render(state))
    output_fn("Game Over")
