import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    """https://adventofcode.com/2026/day/3"""
    from dotenv import load_dotenv
    load_dotenv()

    import sys
    sys.path.append('../..')  # Parent of parent

    import marimo as mo
    import aoc.utils as aoc
    from aoc.grids import str_to_grid, grid_to_str, print_grid

    return aoc, mo, print_grid, str_to_grid


@app.cell
def _(mo):
    day = mo.ui.number(1, 25, value=3, label="Day")
    year = mo.ui.number(2015, 2026, value=2026, label="Year")
    mo.md("## Advent of Code {year} - Day {day}").batch(day=day, year=year)
    return day, year


@app.cell
def _(aoc, day, year):
    input_data = aoc.fetch_input_data(year=year.value, day=day.value).strip()
    return (input_data,)


@app.cell
def _(print_grid, str_to_grid):
    TREE = '#'
    def find_trees(grid: list[list[str]]) -> set[tuple[int, int]]:
        trees = set()
        for r, row in enumerate(grid):
            for c, char in enumerate(row):
                if char == TREE:
                    trees.add((r, c))
        return trees

    def grid_dims(grid: list[list[str]]) -> tuple[int, int]:
        n_rows, n_cols = len(grid), len(grid[0])
        return n_rows, n_cols

    test_input = """\
    #...#
    .....
    .....
    .....
    #...#"""


    # print(repr(test_input))
    test_grid = str_to_grid(test_input)
    print_grid(test_grid)
    test_trees = find_trees(test_grid)
    n_rows, n_cols = grid_dims(test_grid)

    # print(repr(test_input))
    # print(n_rows, n_cols, [len(row) for row in test_grid])
    n_squares = 0
    for tl_candidate in test_trees:
        r, c = tl_candidate # unpack top left candidate
        shortest_edge = min((n_cols - c), (n_rows - r))
        for l in range(1, shortest_edge):
            corners = (
                (r, c+l), # top right candidate
                (r+l, c), # bottom left candidate
                (r+l, c+l), # bottom right candidate
            )
            valid_square :bool = all(corner in test_trees for corner in corners)
            n_squares += valid_square
    return find_trees, grid_dims


@app.cell
def _(find_trees, grid_dims, parse, str_to_grid):
    def solve_part1(input_str: str) -> int:
        grid = str_to_grid(input_str)
        trees = find_trees(grid)
        n_rows, n_cols = grid_dims(grid)

        n_squares = 0
        for tl_candidate in trees:
            r, c = tl_candidate # unpack top left candidate
            shortest_edge = min((n_cols - c), (n_rows - r))
            for l in range(1, shortest_edge):
                corners = (
                    (r, c+l), # top right candidate
                    (r+l, c), # bottom left candidate
                    (r+l, c+l), # bottom right candidate
                )
                valid_square :bool = all(corner in trees for corner in corners)
                n_squares += valid_square
        return n_squares

    def solve_part2(input_str: str) -> int:
        data = parse(input_str)
        return 0

    # test part 2
    # assert solve_part2(test_input) == ...
    return solve_part1, solve_part2


@app.cell
def _(input_data, solve_part1):
    # test part 1
    part1_examples = [
        (""".#..#
    .....
    .....
    .#..#
    .....""", 1),
        ("""#...#
    .....
    .....
    .....
    #...#""", 1),
        (""".....
    .....
    .##..
    .##..
    .....""", 1),
        ("""#.###
    .##.#
    ##.##
    .#.#.
    .##.#""", 1),
        ("""#..#
    .##.
    .##.
    #..#""", 2),
        ("""#...#
    .....
    ..#.#
    .....
    #.#.#""", 2),
        ("""#...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#""", 2),
        (""".##..
    .##.#
    .....
    #.##.
    ..##.""", 2),
        ("""#.#.#
    .....
    #.#.#
    .....
    #.#.#""", 5),
        ("""#####
    #####
    #####
    #####
    #####""", 30),
    ]

    for test, expected in part1_examples:
        assert solve_part1(test) == expected

    print("### Part 1")
    answer1 = solve_part1(input_data)
    print(f"Part 1: {answer1}")
    return


@app.cell
def _(input_data, solve_part2):
    print("### Part 2")
    answer2 = solve_part2(input_data)
    print(f"Part 2: {answer2}")
    return


if __name__ == "__main__":
    app.run()
