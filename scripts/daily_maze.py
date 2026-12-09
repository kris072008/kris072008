"""Draw today's maze and a robot solving it with A*, as an animated SVG.

The maze is seeded from the date, so every day gets a new one and running the
script twice on the same day gives the same picture.

    python scripts/daily_maze.py              # writes maze.svg for today
    python scripts/daily_maze.py --date 2027-01-04 --out /tmp/maze.svg
"""

from __future__ import annotations

import argparse
import datetime as dt
import heapq
import random
from pathlib import Path

COLS, ROWS = 31, 11  # maze cells
CELL = 26  # pixels per grid square
PAD = 20
HEADER = 64

BG = "#0b131b"
WALL = "#1e2a36"
SEARCH = "#2dd4bf"
PATH = "#fbbf24"
TEXT = "#94a3b8"


def make_maze(rng: random.Random) -> list[list[bool]]:
    """Return a grid where True is open floor. Recursive backtracker, then a few
    extra gaps so there is more than one route and A* has a real choice."""
    w, h = 2 * COLS + 1, 2 * ROWS + 1
    grid = [[False] * w for _ in range(h)]
    stack = [(0, 0)]
    seen = {(0, 0)}
    grid[1][1] = True
    while stack:
        cx, cy = stack[-1]
        options = [
            (cx + dx, cy + dy)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
            if 0 <= cx + dx < COLS and 0 <= cy + dy < ROWS and (cx + dx, cy + dy) not in seen
        ]
        if not options:
            stack.pop()
            continue
        nx, ny = rng.choice(options)
        grid[2 * ny + 1][2 * nx + 1] = True
        grid[cy + ny + 1][cx + nx + 1] = True
        seen.add((nx, ny))
        stack.append((nx, ny))

    walls = [
        (x, y)
        for y in range(1, h - 1)
        for x in range(1, w - 1)
        if not grid[y][x] and (x + y) % 2 == 1
    ]
    for x, y in rng.sample(walls, len(walls) // 12):
        grid[y][x] = True
    return grid


def astar(grid, start, goal):
    """Return (cells in the order A* expanded them, final path)."""
    def h(p):
        return abs(p[0] - goal[0]) + abs(p[1] - goal[1])

    frontier = [(h(start), 0, start)]
    came = {start: None}
    cost = {start: 0}
    expanded = []
    closed = set()
    while frontier:
        _, g, cur = heapq.heappop(frontier)
        if cur in closed:
            continue
        closed.add(cur)
        expanded.append(cur)
        if cur == goal:
            break
        x, y = cur
        for nxt in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            nx, ny = nxt
            if not grid[ny][nx] or nxt in closed:
                continue
            ng = g + 1
            if ng < cost.get(nxt, 1 << 30):
                cost[nxt] = ng
                came[nxt] = cur
                heapq.heappush(frontier, (ng + h(nxt), ng, nxt))
    if goal not in came:
        raise RuntimeError("maze has no path from start to goal")
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = came[node]
    return expanded, path[::-1]


def render(day: dt.date) -> str:
    rng = random.Random(day.toordinal())
    grid = make_maze(rng)
    gw, gh = len(grid[0]), len(grid)
    start, goal = (1, 1), (gw - 2, gh - 2)
    expanded, path = astar(grid, start, goal)

    width = gw * CELL + 2 * PAD
    height = gh * CELL + 2 * PAD + HEADER
    oy = PAD + HEADER

    search_t = 7.0  # seconds to show the search
    drive_t = 4.0  # seconds for the robot to drive the path
    hold_t = 3.0
    total = search_t + drive_t + hold_t

    def k(sec: float) -> str:
        return f"{100 * sec / total:.2f}%"

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="Today\'s maze, {day:%d %B %Y}: a robot searches with A* and drives the shortest path.">',
        "<style>",
        f".s{{fill:{SEARCH};opacity:.18}}",
        f".p{{fill:none;stroke:{PATH};stroke-width:{CELL * 0.32:.1f};stroke-linecap:round;stroke-linejoin:round;"
        f"stroke-dasharray:var(--l);stroke-dashoffset:var(--l);animation:p {total}s linear infinite}}",
        f"@keyframes p{{0%,{k(search_t)}{{stroke-dashoffset:var(--l)}}{k(search_t + drive_t)},100%{{stroke-dashoffset:0}}}}",
        "@media (prefers-reduced-motion:reduce){.p{animation:none;stroke-dashoffset:0}}",
        f"text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:{TEXT}}}",
        "</style>",
        f'<rect width="{width}" height="{height}" rx="14" fill="{BG}"/>',
        f'<text x="{PAD}" y="{PAD + 32}" font-size="28">'
        f'<tspan fill="#f1f5f9" font-weight="700">Today\'s maze</tspan> · {day:%d %b %Y} · '
        f'A* searched {len(expanded)} cells, path is {len(path) - 1} steps</text>',
    ]

    walls = []
    for y in range(gh):
        x = 0
        while x < gw:
            if grid[y][x]:
                x += 1
                continue
            run = x
            while run < gw and not grid[y][run]:
                run += 1
            walls.append(f"M{PAD + x * CELL} {oy + y * CELL}h{(run - x) * CELL}v{CELL}h{-(run - x) * CELL}z")
            x = run
    out.append(f'<path d="{"".join(walls)}" fill="{WALL}"/>')

    # Each cell lights up when A* expands it, then dims, and every loop restarts
    # from dark. SMIL keyTimes keep the order on every loop, which a CSS
    # animation-delay would only do on the first one.
    dim = (search_t + drive_t) / total
    for i, (x, y) in enumerate(expanded):
        on = 0.98 * search_t * i / max(len(expanded), 1) / total
        out.append(
            f'<rect class="s" x="{PAD + x * CELL + 3}" y="{oy + y * CELL + 3}" width="{CELL - 6}" '
            f'height="{CELL - 6}" rx="4"><animate attributeName="opacity" dur="{total}s" '
            f'repeatCount="indefinite" values="0;0;.55;.18;0" '
            f'keyTimes="0;{on:.4f};{on + 0.004:.4f};{dim:.4f};1"/></rect>'
        )

    pts = " ".join(f"{PAD + (x + 0.5) * CELL:.0f},{oy + (y + 0.5) * CELL:.0f}" for x, y in path)
    length = (len(path) - 1) * CELL + 1
    out.append(f'<polyline class="p" style="--l:{length}" points="{pts}"/>')

    sx, sy = PAD + (start[0] + 0.5) * CELL, oy + (start[1] + 0.5) * CELL
    gx, gy = PAD + (goal[0] + 0.5) * CELL, oy + (goal[1] + 0.5) * CELL
    out.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{CELL * 0.36:.0f}" fill="{BG}" stroke="{PATH}" stroke-width="3"/>')
    out.append(f'<rect x="{gx - CELL * 0.3:.0f}" y="{gy - CELL * 0.3:.0f}" width="{CELL * 0.6:.0f}" '
               f'height="{CELL * 0.6:.0f}" rx="3" fill="#f472b6"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--date", type=dt.date.fromisoformat, default=dt.datetime.now(dt.timezone.utc).date())
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "maze.svg")
    args = parser.parse_args()
    args.out.write_text(render(args.date), encoding="utf-8")
    print(f"wrote {args.out} for {args.date}")


if __name__ == "__main__":
    main()
