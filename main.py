"""Minimum Spanning Tree Blitz — exact MST total weight.

Kruskal's algorithm with union-find (path halving + union by size).

I/O (program/v1): the grader mounts one graph file, /input/<id>.in, and
expects the answer in /output/<id>.out. Outside the sandbox the same two
directories are named by MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.

Input: first line n m, then m lines "u v w" (0-based endpoints, 0 <= w <
2**62). Loops and repeated edges may occur. Output: one line, the exact
total weight of a minimum spanning tree, or -1 when the graph is not
connected. A one-vertex graph is connected and its answer is 0. The total
can pass 2**63, so it is summed with exact Python integers.
"""

import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    m = nums[1]
    if m == 0:
        return -1
    # Triples are (u, v, w) from index 2 on; sort by weight first.
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while True:
            p = par[ru]
            if p == ru:
                break
            pp = par[p]
            par[ru] = pp
            ru = pp
        rv = v
        while True:
            p = par[rv]
            if p == rv:
                break
            pp = par[p]
            par[rv] = pp
            rv = pp
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    name = next((x for x in names if x.endswith(".in")), names[0])
    case_id = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
