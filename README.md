# shortest-path-blitz
[![shortest-path-blitz](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/a5044673838-gif/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/a5044673838-gif/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast single-source shortest path solver for the make.fun bounty
"Shortest Path Blitz: Fastest Solver Wins". For each query `(s, t)` it
outputs the exact minimum total weight of a directed path from `s` to
`t`, or `-1` if `t` is unreachable. All arithmetic is exact Python
integers (path totals can pass 2^53), and zero-weight edges, parallel
edges, and self-loops are all handled.

How it stays fast: the whole case is parsed in one pass with
`map(int, data.split())`; queries are grouped by source and each
distinct source is searched once with Dijkstra over a binary heap,
stopping as soon as that source's targets are all settled; repeated
`(source, target)` pairs are answered from the same search; and the
distance arrays are version-stamped instead of reallocated per source,
so many-source cases stay cheap. No per-query search, no floats,
standard library only.

## Run it

The grader runs `python3 main.py` (Python 3.13, stdlib only, no
network). The program never reads stdin and never prints answers to
stdout. For each test it reads the one case file in `/input/`
(`<id>.in`) and writes the answers to `/output/<id>.out` (creating
`/output` if needed). Input format: first line `N M Q`, then `M`
lines `u v w` (directed edge `u -> v` of weight `w`), then `Q` lines
`s t`. Output: `Q` lines in query order, one exact integer per line.

To test locally against the kit examples, put one `.in` file alone in
`/input/` and run:

```sh
python3 main.py
diff /output/<id>.out <kit>/examples/reference/<id>.out
```

The four public examples (`ex1-brief`, `ex2-edges`, `ex3-single`,
`p1-practice`) all match their reference outputs byte for byte.
