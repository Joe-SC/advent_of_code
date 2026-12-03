import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    """https://adventofcode.com/2026/day/2"""
    from dotenv import load_dotenv
    load_dotenv()

    import sys
    sys.path.append('../..')  # Parent of parent

    import marimo as mo
    import aoc.utils as aoc

    return aoc, mo


@app.cell
def _(mo):
    day = mo.ui.number(1, 25, value=2, label="Day")
    year = mo.ui.number(2015, 2026, value=2026, label="Year")
    mo.md("## Advent of Code {year} - Day {day}").batch(day=day, year=year)
    return day, year


@app.cell
def _(aoc, day, year):
    input_data = aoc.fetch_input_data(year=year.value, day=day.value).strip()
    return (input_data,)


@app.cell
def _():
    PATTERN = "roygbv"
    test_input = "rybryb"
    from collections import Counter


    return Counter, PATTERN


@app.cell
def _(Counter, PATTERN):
    def solve_part1(input_str: str) -> int:
        pos = 0
        total_dist = 0
        for letter in input_str:
            target = PATTERN.index(letter)
            dist = (target - pos ) % len(PATTERN)
            if dist == 0:
                dist = len(PATTERN)
            total_dist += dist
            # print(f"letter: {letter}, target: {target}, dist: {dist}, total_dist: {total_dist}")
            pos = target
        return total_dist

    def solve_part2(input_str: str) -> int:
        pool = Counter(input_str)
        pos = 0
        total_dist = 0
        for letter in input_str:
            distances = {}
            for possible in pool.keys():
                target = PATTERN.index(possible)
                dist = (target - pos) % len(PATTERN)
                if dist == 0:
                    dist = len(PATTERN)
                distances[possible] = dist
            best = max(distances, key=distances.get)
            total_dist += distances[best]
            pos = PATTERN.index(best)
            pool[best] -= 1
            if pool[best] == 0:
                del pool[best]
        return total_dist

    # test part 1
    assert solve_part1("obbvb") == 16
    assert solve_part1("roygbv") == 11
    assert solve_part1("vbgyor") == 30
    assert solve_part1("vvvvvv") == 35

    # test part 2
    assert solve_part2("vrvbvg") == 33
    assert solve_part2("groovyyoyo") == 55
    assert solve_part2("roygbvroygbvroygbv") == 103
    return solve_part1, solve_part2


@app.cell
def _(input_data, solve_part1):
    print("### Part 1")
    answer1 = solve_part1(input_data.strip())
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
