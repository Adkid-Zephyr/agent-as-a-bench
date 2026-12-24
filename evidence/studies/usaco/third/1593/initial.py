import random


def _identity(n):
    return list(range(1, n + 1))


def _reverse(n):
    return list(range(n, 0, -1))


def _rotate(n, shift):
    shift %= n
    return list(range(shift + 1, n + 1)) + list(range(1, shift + 1))


def _adjacent_swaps(n, offset=0):
    p = list(range(1, n + 1))
    start = offset & 1
    for i in range(start, n - 1, 2):
        p[i], p[i + 1] = p[i + 1], p[i]
    return p


def _alternating(n):
    p = []
    lo, hi = 1, n
    while lo <= hi:
        p.append(hi)
        hi -= 1
        if lo <= hi:
            p.append(lo)
            lo += 1
    return p


def _block_shuffle(n, rng, block):
    p = list(range(1, n + 1))
    for left in range(0, n, block):
        right = min(n, left + block)
        part = p[left:right]
        rng.shuffle(part)
        p[left:right] = part
    return p


def _block_reverse(n, block):
    p = list(range(1, n + 1))
    for left in range(0, n, block):
        right = min(n, left + block)
        p[left:right] = reversed(p[left:right])
    return p


def _random_perm(n, rng):
    p = list(range(1, n + 1))
    rng.shuffle(p)
    return p


def _cycle_blocks(n, block):
    p = list(range(1, n + 1))
    for left in range(0, n, block):
        right = min(n, left + block)
        if right - left > 1:
            p[left:right] = p[left + 1:right] + p[left:left + 1]
    return p


def _two_way_shuffle(n):
    evens = list(range(2, n + 1, 2))
    odds = list(range(1, n + 1, 2))
    return evens + odds


def _make_case(n, kind, rng):
    if n <= 1:
        return [1]
    if kind == 0:
        return _identity(n)
    if kind == 1:
        return _reverse(n)
    if kind == 2:
        return _rotate(n, rng.randrange(n))
    if kind == 3:
        return _adjacent_swaps(n, rng.randrange(2))
    if kind == 4:
        return _alternating(n)
    if kind == 5:
        return _block_shuffle(n, rng, rng.randint(2, 12))
    if kind == 6:
        return _block_reverse(n, rng.randint(2, 20))
    if kind == 7:
        return _random_perm(n, rng)
    if kind == 8:
        return _cycle_blocks(n, rng.randint(2, 15))
    if kind == 9:
        return _two_way_shuffle(n)
    if kind == 10:
        p = _identity(n)
        changes = max(1, n // 20)
        for _ in range(changes):
            a = rng.randrange(n)
            b = rng.randrange(n)
            p[a], p[b] = p[b], p[a]
        return p
    p = _identity(n)
    for left in range(0, n, 3):
        right = min(n, left + 3)
        if right - left == 3:
            p[left], p[left + 1], p[left + 2] = p[left + 2], p[left], p[left + 1]
    return p


def gen(seed: int) -> str:
    rng = random.Random(seed)
    profile = seed % 6

    if profile == 0:
        sizes = [1, 2, 3, 4, 5, 12000]
    elif profile == 1:
        sizes = [2, 7, 16, 101, 1500, 9000]
    elif profile == 2:
        sizes = [1, 6, 17, 64, 777, 11000]
    elif profile == 3:
        sizes = [3, 8, 25, 256, 2048, 9500]
    elif profile == 4:
        sizes = [4, 9, 32, 513, 3000]
    else:
        sizes = [1, 2, 10, 100, 1000, 14000]

    kinds = [
        (seed + 1) % 12,
        (seed // 3 + 2) % 12,
        (seed // 5 + 4) % 12,
        (seed // 7 + 6) % 12,
        (seed // 11 + 8) % 12,
        (seed // 13 + 10) % 12,
    ]

    t = min(6, len(sizes))
    cases = []
    total_chars = 2
    for i in range(t):
        n = sizes[i]
        kind = kinds[i]
        p = _make_case(n, kind, rng)
        cases.append((n, p))
        total_chars += len(str(n)) + 2 + sum(len(str(x)) + 1 for x in p)

    while total_chars > 99000 and cases:
        n, _ = cases[-1]
        if n <= 2000:
            cases.pop()
            continue
        new_n = max(1000, int(n * 0.72))
        new_p = _make_case(new_n, kinds[len(cases) - 1], rng)
        cases[-1] = (new_n, new_p)
        total_chars = 2 + sum(
            len(str(nn)) + 2 + sum(len(str(x)) + 1 for x in pp)
            for nn, pp in cases
        )

    out = [str(len(cases))]
    for n, p in cases:
        out.append(str(n))
        out.append(" ".join(map(str, p)))
    return "\n".join(out) + "\n"