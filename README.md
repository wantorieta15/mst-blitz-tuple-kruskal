![Make Fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wantorieta15/mst-blitz-tuple-kruskal/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wantorieta15/mst-blitz-tuple-kruskal/reward.svg)

Bounty: [Minimum Spanning Tree Blitz on make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz

Fast exact MST solver in pure Python 3.13 (standard library only).

## Approach

- **Kruskal's algorithm** over a plain list of `(weight, u, v)` tuples built
  directly from the whitespace-split input bytes, sorted once with the
  built-in Timsort.
- **Union-find** with path halving and **union by size** to test whether an
  edge connects two different components; the scan stops as soon as `n - 1`
  edges have been accepted.
- Early exits: `n == 1` answers `0`, and `m < n - 1` answers `-1` without
  sorting. If fewer than `n - 1` edges can be taken, the graph is
  disconnected and the answer is `-1`.
- Weights up to `2**62 - 1` and the total are handled with Python's exact
  arbitrary-precision integers.

## I/O

- Reads the single `<id>.in` file from `/input` (override with the
  `MST_INPUT_DIR` environment variable).
- Input: `n m`, then `m` lines `u v w` with 0-based vertices
  (`n <= 50000`, `m <= 100000`); self-loops and parallel edges are allowed.
- Writes the exact MST total weight (or `-1`) as a single line to
  `/output/<id>.out` (override with `MST_OUTPUT_DIR`), directly via
  `open()` with mode `0o644`.
