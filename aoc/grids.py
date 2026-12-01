from typing import Iterable

def str_to_grid(grid_str: str) -> Iterable[Iterable[str]]:
    return [list(row) for row in grid_str.splitlines()]

def grid_to_str(grid: Iterable[Iterable[str]]) -> str:
    return '\n'.join([''.join(row) for row in grid])

def print_grid(grid: Iterable[Iterable[str]]):
    print(grid_to_str(grid))