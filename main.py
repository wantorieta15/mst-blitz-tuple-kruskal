#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz solver (Akun 2).

Reads the single ``<id>.in`` file from the input directory and writes the
exact total weight of a minimum spanning tree (or ``-1`` when the graph is
disconnected) to ``<id>.out`` in the output directory.

Approach: Kruskal's algorithm over a plain list of ``(weight, u, v)`` tuples,
sorted with the built-in Timsort.  Connectivity is tracked with a union-find
(disjoint set) using path halving and union by size, and the scan stops as
soon as ``n - 1`` edges have been taken.

Input format: ``n m`` followed by ``m`` lines ``u v w`` (0-based vertices,
``n <= 50000``, ``m <= 100000``, ``0 <= w <= 2**62 - 1``; self-loops and
parallel edges are allowed).  A single vertex yields ``0``.

The input/output directories default to ``/input`` and ``/output`` and can be
overridden with the ``MST_INPUT_DIR`` / ``MST_OUTPUT_DIR`` environment
variables for local testing.

Standard library only.
"""

import os
import sys


def solve() -> None:
    input_dir = os.environ.get("MST_INPUT_DIR", "/input")
    output_dir = os.environ.get("MST_OUTPUT_DIR", "/output")

    # Locate the single .in file in the input directory.
    in_name = None
    for name in os.listdir(input_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        raise FileNotFoundError(f"no .in file found in {input_dir!r}")
    case_id = in_name[: -len(".in")]

    with open(os.path.join(input_dir, in_name), "rb") as fh:
        data = fh.read()

    tokens = iter(data.split())
    n = int(next(tokens))
    m = int(next(tokens))

    if n == 1:
        answer = 0
    elif m < n - 1:
        # Too few edges to possibly connect every vertex.
        answer = -1
    else:
        # Build (weight, u, v) tuples straight from the token stream.
        edges = [(int(w), int(u), int(v)) for u, v, w in zip(tokens, tokens, tokens)]
        edges.sort()

        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            # Path halving: point every other node on the path at its
            # grandparent while walking up to the root.
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        total = 0
        taken = 0
        needed = n - 1
        for w, u, v in edges:
            if u == v:
                # Self-loops can never join two components; skip the
                # two find() calls entirely.
                continue
            ru = find(u)
            rv = find(v)
            if ru == rv:
                continue
            # Union by size: attach the smaller tree under the larger one.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == needed:
                break

        answer = total if taken == needed else -1

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, case_id + ".out")
    # Write directly (no temp file / atomic rename) and make the result
    # world-readable so a grader running as another uid can read it.
    with open(out_path, "w") as fh:
        fh.write(f"{answer}\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    sys.exit(solve())
