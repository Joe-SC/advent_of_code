import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    """https://adventofcode.com/2025/day1/"""
    from dotenv import load_dotenv
    load_dotenv()

    import sys 
    sys.path.append('../..')  # Parent of parent

    import marimo as mo
    import aoc.utils as aoc

    return aoc, mo


@app.cell
def _(mo):
    # hey Marimo is pretty neat!
    day = mo.ui.number(1, 25, value=1, label="Day")
    year = mo.ui.number(2015, 2026, value=2026, label="Year")
    mo.md("## Advent of Code {year} - Day {day}").batch(day=day, year=year)
    return day, year


@app.cell
def _(aoc, day, year):
    input_data = aoc.fetch_input_data(year=year.value, day=day.value)
    lines = input_data.strip().splitlines()
    print(f"Loaded {len(lines)} lines of input")
    return (input_data,)


@app.cell
def _():
    test_input = """\
    57
    57
    55
    57
    76
    78
    57
    45
    43
    78
    43
    76
    43
    78
    57
    45
    57
    76
    43
    43
    76"""
    return (test_input,)


@app.cell
def _(test_input):
    # import things to feel something
    from collections import Counter
    import math

    def count_stuff(input_str: str) -> Counter:
        # wow so _pythonic_
        cnt = Counter()
        for x_str in input_str.splitlines():
            x = int(x_str)
            cnt[x] += 1
        return cnt

    def solve_part1(input_str: str) -> int:
        cnt = count_stuff(input_str)
        return math.prod([k for k, _ in cnt.most_common(3)])

    def solve_part2(input_str: str) -> int:
        cnt = count_stuff(input_str)
        return math.prod([k for k, _ in cnt.most_common()][-3:])

    assert solve_part1(test_input) == 186276
    assert solve_part2(test_input) == 193050
    return solve_part1, solve_part2


@app.cell
def _(input_data, solve_part1):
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
