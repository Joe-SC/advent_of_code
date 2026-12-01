"""https://adventofcode.com/2025/day11/"""
from dotenv import load_dotenv
load_dotenv()
import sys 
sys.path.append('../..') # Parent of parent
from aoc.utils import fetch_input_data
from collections import defaultdict

TEST_INPUT_1 = """\
aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out"""

def str_to_graph(input_str):
    graph = defaultdict(list)
    for line in input_str.splitlines():
        in_str, out_str = line.split(':')
        graph[in_str] = out_str.split()
    return graph

def find_all_paths(graph, start, end, path=[]):
    path = path + [start]
    if start == end:
        return [path]

    if start not in graph:
        return []
    all_paths = []
    
    for neighbor in graph[start]:
        if neighbor not in path:
            new_paths = find_all_paths(graph, neighbor, end, path)
            all_paths.extend(new_paths)
    
    return all_paths

def solve_part1(input_str):
    graph = str_to_graph(input_str)
    paths = find_all_paths(graph, 'you', 'out')
    n_paths = len(paths)
    return n_paths

if __name__ == "__main__":
    puzzle_input = fetch_input_data(2025, 11)
    assert solve_part1(TEST_INPUT_1) == 5
    part1_solution = solve_part1(puzzle_input)
    print(f'Part 1: {part1_solution}')