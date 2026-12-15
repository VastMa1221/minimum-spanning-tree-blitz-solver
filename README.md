# Minimum Spanning Tree Blitz solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/VastMa1221/minimum-spanning-tree-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/VastMa1221/minimum-spanning-tree-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight in Python 3 (standard library only).

## Approach

- Parse the whole input as integers in one pass (`map(int, data.split())`),
  then slice out the edge columns with stride slicing.
- Slice out the edge columns with stride slicing and sort edge indices by
  weight with the built-in sort (measured faster than sorting
  `(weight, u, v)` tuples), so edges are visited in increasing weight
  order (Kruskal's algorithm).
- Union-find with path halving and union by size, inlined in the main loop;
  self-loops and intra-component edges are rejected by the root check.
- Stop as soon as `n - 1` edges are taken; if the edges run out first the
  graph is disconnected and the answer is `-1`. A single vertex answers `0`.
- All arithmetic uses exact Python integers, so totals beyond 2^63 are exact.

## I/O

File mode: processes every case file in `/input/<id>.in` and writes the
matching `/output/<id>.out`. If `/input` is missing or empty, reads stdin
and writes stdout (for local testing).

Input is `n m` followed by `m` lines `u v w` (undirected edges, vertices
`0..n-1`). Output is one line: the MST total weight, or `-1` if the graph
is disconnected.
