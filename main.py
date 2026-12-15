#!/usr/bin/env python3
"""Minimum spanning tree total weight: Kruskal + union-find.

Reads each case file in /input/<id>.in and writes /output/<id>.out.
Falls back to stdin -> stdout when /input is missing or empty.
Python 3.13, standard library only.
"""
import os
import sys

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Solve one case given as bytes; return output as bytes."""
    if not data:
        return b""
    ints = list(map(int, data.split()))
    n = ints[0]
    if n <= 1:
        return b"0\n"
    # Edge columns via C-speed stride slicing; sort edge indices by
    # weight (faster than building and sorting (w, u, v) tuples).
    us = ints[2::3]
    vs = ints[3::3]
    ws = ints[4::3]
    del ints
    order = sorted(range(len(ws)), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        # Find roots with path halving, inlined for speed.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue  # same component (also rejects self-loops)
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += ws[i]
        taken += 1
        if taken == need:
            return str(total).encode() + b"\n"
    return b"-1\n"


def main():
    in_files = []
    if os.path.isdir(INPUT_DIR):
        for name in sorted(os.listdir(INPUT_DIR)):
            path = os.path.join(INPUT_DIR, name)
            if os.path.isfile(path):
                in_files.append(path)
    if not in_files:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for in_path in in_files:
        with open(in_path, "rb") as fh:
            data = fh.read()
        out = solve(data)
        name = os.path.basename(in_path)
        stem = name.rsplit(".", 1)[0] if "." in name else name
        with open(os.path.join(OUTPUT_DIR, stem + ".out"), "wb") as fh:
            fh.write(out)


if __name__ == "__main__":
    main()
