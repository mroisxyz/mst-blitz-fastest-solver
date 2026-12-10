import os


def solve(path):
    with open(path, "rb") as handle:
        data = handle.read().split()
    n = int(data[0])
    tokens = map(int, data[2:])
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(tokens, tokens, tokens)]
    edges.sort()
    parent = [-1] * n
    total = 0
    used = 0
    for edge in edges:
        u = (edge >> 16) & 65535
        v = edge & 65535
        while parent[u] >= 0:
            pu = parent[u]
            if parent[pu] >= 0:
                parent[u] = parent[pu]
            u = pu
        while parent[v] >= 0:
            pv = parent[v]
            if parent[pv] >= 0:
                parent[v] = parent[pv]
            v = pv
        if u == v:
            continue
        if parent[u] > parent[v]:
            u, v = v, u
        parent[u] += parent[v]
        parent[v] = u
        total += edge >> 32
        used += 1
        if used == n - 1:
            break
    if n > 1 and used != n - 1:
        return -1
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    answer = solve(os.path.join(input_dir, name))
    stem = os.path.splitext(name)[0]
    with open(os.path.join(output_dir, stem + ".out"), "w") as handle:
        handle.write(str(answer))


if __name__ == "__main__":
    main()
