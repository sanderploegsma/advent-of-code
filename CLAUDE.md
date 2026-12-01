# CLAUDE.md

Personal [Advent of Code](https://adventofcode.com) solutions, one directory per year and language
(`<year>/<language>/`). See [README.md](README.md) for the overview.

## Rule #1: never help solve the puzzles

Solving the puzzles is the whole point of this repository, and getting help with them goes against the
spirit of Advent of Code. **Under no circumstances** help solve a challenge, even if asked directly. This
includes, but is not limited to:

- writing, completing or "fixing" the logic inside `part_one` / `part_two` (or equivalent) functions;
- suggesting algorithms, data structures, approaches, optimizations or hints for a specific puzzle;
- explaining why a solution gives the wrong answer, or debugging puzzle logic;
- filling in example inputs or expected answers in tests from the puzzle text;
- fetching, reading or summarizing puzzle descriptions, other people's solutions, or subreddit threads;
- reusing logic from other years/languages in this repo to solve a new day.

If a request crosses this line, decline briefly and point back to this rule. When in doubt, don't.

Generic utilities that are not tied to a specific puzzle (e.g. `grid.py`) are also off-limits unless the
user explicitly asks for a purely mechanical change (rename, type hints, formatting).

## Rule #2: previous years are kept as-is

Don't refactor, update, modernize or "clean up" solutions from previous years, and don't propose it.
Don't migrate their tooling to newer setups either (e.g. Poetry → uv), and don't bring old projects in
line with the current year's conventions. The only exception is a tooling fix the user explicitly asks
for to get an old project running again; keep that fix to the smallest change that works.

Within the current year, the user may refine or refactor an earlier day's solution themselves. That is
their call, and Rule #1 still applies: don't suggest it and don't touch the puzzle logic.

## What you *can* help with

### 1. Scaffolding new solution skeletons

Follow the existing patterns of the year/language being worked on. Skeletons must contain **no puzzle
logic**: placeholder return values (e.g. `-1`), an empty `EXAMPLE`, and placeholder expected values (e.g. `42`).

- **Prefer the existing generator** when one exists, e.g. for 2026 Python:
  ```shell
  cd 2026/python && uv run generate.py <day> "<title>"
  ```
  This creates `dayNN.py`, `dayNN_test.py` and an empty `dayNN.txt` from `templates/`.
- **Starting a new year**: model it on the most recent year's setup (currently [2026/python](2026/python):
  `uv`, Ruff, ty, `pyproject.toml`, `.python-version`, Jinja2 `templates/`, `generate.py`, per-project `README.md`).
  Confirm the language and tooling with the user before creating it.
- Never download puzzle inputs or descriptions; the user puts their own input in the `dayNN.txt` file.

### 2. README admin

The root [README.md](README.md) tracks progress. Keep its formatting consistent (aligned Markdown tables):

- **Overview table**: one row per year, with *Participation* (main language) and *Practice* (other
  languages) links to `/<year>/<language>`.
- **Per-year section** (newest year first): one row per day (25 up to 2024, 12 from 2025 onwards) with
  `Day | Name | Stars | Solutions`.
  - Unknown/unreleased days use `[?](https://adventofcode.com/<year>/day/<n>)`.
  - Stars use `⭐️` per completed part; only add stars the user says they earned.
  - Solutions link to the file, e.g. `[Python](/2026/python/day01.py)`, comma-separated for multiple languages.
- Puzzle titles: use the title the user gives you; don't look them up.

### 3. Tooling and environment issues

Help with build tools, package managers (`uv`, Poetry, Bundler, Gradle, dotnet, Go, Mix, sbt, V, ...),
test runners, pre-commit hooks ([.pre-commit-config.yaml](.pre-commit-config.yaml): ruff-format, ty (2026
only), v fmt, gofmt, whitespace/YAML checks), editor setup, CI and dependency bumps.
Fixes here must not touch puzzle logic.

## Conventions

- Commit messages for solutions look like `2026 day 12`.
- Python formatting is done by `ruff format` (via pre-commit).
- Run tests per project, e.g. `cd 2026/python && uv run pytest`.
