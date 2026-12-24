import random
import heapq


def _path(n):
    return [(i, i + 1) for i in range(n - 1)]


def _star(n):
    return [(0, i) for i in range(1, n)]


def _binary_tree(n):
    return [((i - 1) // 2, i) for i in range(1, n)]


def _ternary_tree(n):
    return [((i - 1) // 3, i) for i in range(1, n)]


def _double_star(n):
    if n <= 2:
        return _path(n)
    a, b = 0, 1
    edges = [(a, b)]
    for i in range(2, n):
        edges.append((a if i % 2 == 0 else b, i))
    return edges


def _broom(n):
    if n <= 2:
        return _path(n)
    spine = max(2, n // 3)
    edges = [(i, i + 1) for i in range(spine - 1)]
    for i in range(spine, n):
        edges.append((spine - 1, i))
    return edges


def _caterpillar(n, rng):
    if n <= 2:
        return _path(n)
    spine = max(2, int(n ** 0.5) * 2)
    spine = min(spine, n - 1)
    edges = [(i, i + 1) for i in range(spine - 1)]
    for i in range(spine, n):
        edges.append((rng.randrange(spine), i))
    return edges


def _recursive_tree(n, rng):
    return [(rng.randrange(i), i) for i in range(1, n)]


def _preferential_tree(n, rng):
    if n <= 1:
        return []
    edges = [(0, 1)]
    choices = [0, 1]
    for i in range(2, n):
        p = choices[rng.randrange(len(choices))]
        edges.append((p, i))
        choices.append(p)
        choices.append(i)
    return edges


def _prufer_tree(n, rng):
    if n <= 2:
        return _path(n)
    degree = [1] * n
    seq = [rng.randrange(n) for _ in range(n - 2)]
    for x in seq:
        degree[x] += 1

    leaves = [i for i in range(n) if degree[i] == 1]
    heapq.heapify(leaves)
    edges = []

    for x in seq:
        leaf = heapq.heappop(leaves)
        edges.append((leaf, x))
        degree[leaf] -= 1
        degree[x] -= 1
        if degree[x] == 1:
            heapq.heappush(leaves, x)

    a = heapq.heappop(leaves)
    b = heapq.heappop(leaves)
    edges.append((a, b))
    return edges


def _make_tree(n, mode, rng):
    if mode == 0:
        return _path(n)
    if mode == 1:
        return _star(n)
    if mode == 2:
        return _binary_tree(n)
    if mode == 3:
        return _ternary_tree(n)
    if mode == 4:
        return _double_star(n)
    if mode == 5:
        return _broom(n)
    if mode == 6:
        return _caterpillar(n, rng)
    if mode == 7:
        return _recursive_tree(n, rng)
    if mode == 8:
        return _preferential_tree(n, rng)
    return _prufer_tree(n, rng)


def _permute_edges(n, edges, rng, style):
    if style == 0:
        p = list(range(n))
    elif style == 1:
        p = list(range(n - 1, -1, -1))
    elif style == 2:
        p = list(range(n))
        rng.shuffle(p)
    elif style == 3:
        p = list(range(n))
        for i in range(0, n - 1, 2):
            p[i], p[i + 1] = p[i + 1], p[i]
    else:
        p = list(range(n))
        half = n // 2
        for i in range(half):
            p[i], p[n - 1 - i] = p[n - 1 - i], p[i]
        if n > 3:
            rng.shuffle(p[:n // 3])

    return [(p[a] + 1, p[b] + 1) for a, b in edges]


def gen(seed: int) -> str:
    rng = random.Random(seed)
    profile = seed % 6

    if profile == 0:
        sizes = [2, 3, 4, 5, 8, 12]
    elif profile == 1:
        sizes = [2, 17, 101, 700]
    elif profile == 2:
        sizes = [8, 64, 1200]
    elif profile == 3:
        sizes = [3, 3000, 3200]
    elif profile == 4:
        sizes = [100, 800, 5500]
    else:
        sizes = [6000]

    out = [str(len(sizes))]
    for case_id, n in enumerate(sizes):
        mode = (seed * 7 + case_id * 5 + rng.randrange(11)) % 10
        style = (seed + case_id * 3 + rng.randrange(5)) % 5

        if n <= 5:
            mode = (case_id + seed) % 4
        elif case_id == 0 and profile == 4:
            mode = 1
        elif case_id == 1 and profile == 3:
            mode = 0

        edges = _make_tree(n, mode, rng)
        edges = _permute_edges(n, edges, rng, style)
        out.extend(f"{u} {v}" for u, v in edges)

    return "\n".join(out) + "\n"