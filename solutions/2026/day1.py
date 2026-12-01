import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def __():
    import marimo as mo
    import aoc.utils as aoc
    return aoc, mo


@app.cell
def __(mo):
    day = mo.ui.number(1, 25, value=1, label="Day")
    year = mo.ui.number(2015, 2026, value=2026, label="Year")
    (
        mo.md(f"## Advent of Code {year.value} - Day {day.value}")
        .batch(day, year)
    )
    return day, year


@app.cell
def __(aoc, day, year):
    input_data = aoc.fetch_input_data(year=year.value, day=day.value)
    lines = input_data.strip().splitlines()
    print(f"Loaded {len(lines)} lines of input")
    return input_data, lines


@app.cell
def __():
    print("### Part 1")
    answer1 = "TODO"
    print(f"Part 1: {answer1}")
    return answer1,


@app.cell
def __():
    print("### Part 2")
    answer2 = "TODO"
    print(f"Part 2: {answer2}")
    return answer2,


if __name__ == "__main__":
    app.run()