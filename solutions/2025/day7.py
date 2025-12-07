"""https://adventofcode.com/2025/day7/"""
from dotenv import load_dotenv
load_dotenv()
import sys 
sys.path.append('../..') # Parent of parent
from aoc.utils import fetch_input_data
from aoc.grids import str_to_grid
START = 'S'
BEAM = '|'
SPLITTER = '^'
test_input = """\
.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............\
"""

def solve_part1(input_str:str)->int:
    grid = str_to_grid(input_str)
    height, width = len(grid), len(grid[0])
    active_beams = set()

    for c in grid[0]:
        if c == START:
            active_beams.add(grid[0].index(c))
            break

    total_splits = 0
    for y in range(height):
        next_row_beams = set()
        for x in active_beams:
            if x < 0 or x >= width:
                continue
            char = grid[y][x]
            
            if char == SPLITTER:
                total_splits += 1
                next_row_beams.add(x - 1)
                next_row_beams.add(x + 1)
            else:
                next_row_beams.add(x)
        active_beams = next_row_beams

    return total_splits

if __name__ == "__main__":
    puzzle_input = fetch_input_data(2025,7)
    assert solve_part1(test_input) == 21
    part1_solution = solve_part1(puzzle_input)
    print(f'Part 1: {part1_solution}')
