"""Atrod un attēlo ceļu teksta labirintā."""

import argparse
from collections import deque
from pathlib import Path
from time import perf_counter


def load_maze(path):
    rows = path.read_text(encoding="utf-8-sig").splitlines()
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Kartei jābūt taisnstūrim ar vienāda garuma rindām.")

    markers = {"A": [], "B": []}
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            if cell not in "# AB":
                raise ValueError(f"Neatļauts simbols {cell!r} rindā {y + 1}.")
            if cell in markers:
                markers[cell].append((y, x))

    if len(markers["A"]) != 1 or len(markers["B"]) != 1:
        raise ValueError("Kartē jābūt tieši vienam A un vienam B.")
    return rows, markers["A"][0], markers["B"][0]


def find_path(rows, start, goal, *, breadth_first):
    pending = deque([start])
    previous = {start: None}
    take_next = pending.popleft if breadth_first else pending.pop

    while pending:
        position = take_next()
        if position == goal:
            path = []
            while position is not None:
                path.append(position)
                position = previous[position]
            return path[::-1]

        y, x = position
        for next_y, next_x in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            neighbor = (next_y, next_x)
            if (
                0 <= next_y < len(rows)
                and 0 <= next_x < len(rows[0])
                and rows[next_y][next_x] != "#"
                and neighbor not in previous
            ):
                previous[neighbor] = position
                pending.append(neighbor)

    return None


def show_solution(rows, path):
    drawing = [list(row) for row in rows]
    if path:
        for y, x in path[1:-1]:
            drawing[y][x] = "."
    print("\n".join("".join(row) for row in drawing))


def main():
    parser = argparse.ArgumentParser(description="Atrisini labirintu ar BFS un DFS.")
    parser.add_argument("kartes", nargs="*", type=Path, help="Teksta karšu failu ceļi")
    args = parser.parse_args()
    maps = args.kartes or sorted(Path(__file__).resolve().parent.glob("*.txt"))
    if not maps:
        parser.error("Programmas mapē nav neviena .txt kartes faila.")

    failed = False
    for path in maps:
        print(f"\n{path.name}")
        try:
            rows, start, goal = load_maze(path)
        except (OSError, ValueError) as error:
            print(f"Kļūda: {error}")
            failed = True
            continue

        for name, breadth_first in (("BFS", True), ("DFS", False)):
            started = perf_counter()
            solution = find_path(rows, start, goal, breadth_first=breadth_first)
            elapsed_ms = (perf_counter() - started) * 1000
            result = f"{len(solution) - 1} soļi" if solution else "ceļš nav atrodams"
            print(f"{name}: {result}, {elapsed_ms:.3f} ms")
            show_solution(rows, solution)

    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
