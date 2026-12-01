"""https://adventofcode.com/2025/day8/"""
from dotenv import load_dotenv
load_dotenv()
import sys 
sys.path.append('../..') # Parent of parent
from aoc.utils import fetch_input_data
from aoc.grids import str_to_grid

TEST_INPUT = """\
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689\
"""


if __name__ == "__main__":
    puzzle_input = fetch_input_data(2025,8)
    assert solve_part1(test_input) == 40
    part1_solution = solve_part1(puzzle_input)
    print(f'Part 1: {part1_solution}')
