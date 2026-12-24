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
    edges = [(0, 1)]
    for i in range(2, n):
        edges.append((0 if i & 1 else 1, i))
    return edges


def _broom(n):
    if n <= 2:
        return _path(n)
    spine = max(2, n // 3)
    edges = [(i, i + 1) for i in range(spine - 1)]
    edges.extend((spine - 1, i) for i in range(spine, n))
    return edges


def _caterpillar(n, rng):
    if n <= 2:
        return _path(n)
    spine = min(n - 1, max(2, 2 * int(n ** 0.5)))
    edges = [(i, i + 1) for i in range(spine - 1)]
    edges.extend((rng.randrange(spine), i) for i in range(spine, n))
    return edges


def _recursive_tree(n, rng):
    return [(rng.randrange(i), i) for i in range(1, n)]


def _preferential_tree(n, rng):
    if n <= 1:
        return []
    edges = [(0, 1)]
    choices = [0, 1]
    for i in range(2, n):
        parent = choices[rng.randrange(len(choices))]
        edges.append((parent, i))
        choices.append(parent)
        choices.append(i)
    return edges


def _prufer_tree(n, rng):
    if n <= 2:
        return _path(n)

    sequence = [rng.randrange(n) for _ in range(n - 2)]
    degree = [1] * n
    for x in sequence:
        degree[x] += 1

    leaves = [i for i in range(n) if degree[i] == 1]
    heapq.heapify(leaves)
    edges = []

    for x in sequence:
        leaf = heapq.heappop(leaves)
        edges.append((leaf, x))
        degree[leaf] -= 1
        degree[x] -= 1
        if degree[x] == 1:
            heapq.heappush(leaves, x)

    edges.append((heapq.heappop(leaves), heapq.heappop(leaves)))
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


def _relabel(n, edges, rng, style):
    if style == 0:
        perm = list(range(n))
    elif style == 1:
        perm = list(range(n - 1, -1, -1))
    elif style == 2:
        perm = list(range(n))
        rng.shuffle(perm)
    elif style == 3:
        perm = list(range(n))
        for i in range(0, n - 1, 2):
            perm[i], perm[i + 1] = perm[i + 1], perm[i]
    else:
        perm = list(range(n))
        for i in range(n // 2):
            j = n - 1 - i
            perm[i], perm[j] = perm[j], perm[i]
        if n >= 6:
            left = n // 3
            part = perm[:left]
            rng.shuffle(part)
            perm[:left] = part

    return [(perm[a] + 1, perm[b] + 1) for a, b in edges]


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
        if n <= 5:
            mode = (seed + case_id) % 4
        elif profile == 4 and case_id == 0:
            mode = 1
        elif profile == 3 and case_id == 1:
            mode = 0
        else:
            mode = (seed * 7 + case_id * 5 + rng.randrange(10)) % 10

        style = (seed + 3 * case_id + rng.randrange(5)) % 5
        edges = _make_tree(n, mode, rng)
        edges = _relabel(n, edges, rng, style)

        out.append(str(n))
        out.extend(f"{u} {v}" for u, v in edges)

    return "\n".join(out) + "\n"