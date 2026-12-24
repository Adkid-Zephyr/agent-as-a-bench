import random


def _pick_k(rng, n, mode):
    if mode == 0:
        return rng.choice([1, 2, 10, 10**6, 10**18])
    if mode == 1:
        return rng.choice([1, 2, n, 2 * n, 10, 50, 10**18])
    if mode == 2:
        return rng.choice([
            rng.randint(1, max(1, 3 * n)),
            rng.randint(1, 10**6),
            10**12,
            10**18,
        ])
    if mode == 3:
        return rng.choice([
            1,
            n // 2 + 1,
            10**3,
            10**9,
            10**15,
            10**18,
        ])
    if mode == 4:
        return rng.choice([1, 2, 3, 10**9, 10**18])
    return rng.choice([
        rng.randint(1, 2 * n),
        rng.randint(1, 10**9),
        10**12,
        10**18,
    ])


def _make_case(rng, mode, position, total_cases):
    if mode == 0:
        n = 1
        a = [rng.choice([0, 1, 5, 10**9, rng.randint(0, 10**9)])]
        b = [rng.choice([0, 1, 3, 10**9, rng.randint(0, 10**9)])]
        k = _pick_k(rng, n, mode)
        return n, k, a, b

    if mode == 1:
        n = rng.randint(2, 8)
        pattern = rng.randrange(6)
        if pattern == 0:
            a = [0] * n
            b = [0] * n
        elif pattern == 1:
            a = [10**9] * n
            b = [0] * n
        elif pattern == 2:
            a = [rng.choice([0, 1, 2]) for _ in range(n)]
            b = [rng.choice([0, 1, 2]) for _ in range(n)]
        elif pattern == 3:
            a = [i for i in range(n)]
            b = [n - 1 - i for i in range(n)]
        elif pattern == 4:
            a = [10**9 if i == 0 else 0 for i in range(n)]
            b = [0 if i == n - 1 else 10**9 for i in range(n)]
        else:
            a = [rng.choice([0, 1, 10, 10**9]) for _ in range(n)]
            b = [rng.choice([0, 1, 10, 10**9]) for _ in range(n)]
        k = _pick_k(rng, n, mode)
        return n, k, a, b

    if mode == 2:
        n = rng.randint(12, 70)
        pool = [0, 1, 2, 3, 5, 10, 100, 10**6, 10**9]
        a = []
        b = []
        for i in range(n):
            if i % 7 == 0:
                a.append(rng.choice([0, 10**9]))
            else:
                a.append(rng.choice(pool + [rng.randint(0, 10**9)]))
            if i % 9 == 0:
                b.append(rng.choice([0, 10**9]))
            else:
                b.append(rng.choice(pool + [rng.randint(0, 10**9)]))
        k = _pick_k(rng, n, mode)
        return n, k, a, b

    if mode == 3:
        n = rng.randint(60, 220)
        base = rng.randint(0, 10**9)
        style = rng.randrange(5)
        a = []
        b = []
        for i in range(n):
            if style == 0:
                x = max(0, min(10**9, base + rng.randint(-20, 20)))
                y = max(0, min(10**9, base + rng.randint(-20, 20)))
            elif style == 1:
                x = (i % 5) * 250_000_000
                y = 10**9 - (i % 5) * 250_000_000
            elif style == 2:
                x = 10**9 if i % 11 == 0 else rng.randint(0, 100)
                y = 0 if i % 13 == 0 else rng.randint(0, 100)
            elif style == 3:
                x = max(0, min(10**9, base + (i - n // 2) * 1000))
                y = max(0, min(10**9, base - (i - n // 2) * 1000))
            else:
                x = rng.choice([0, 10**9, rng.randint(0, 10**9)])
                y = rng.choice([0, 10**9, rng.randint(0, 10**9)])
            a.append(x)
            b.append(y)
        k = _pick_k(rng, n, mode)
        return n, k, a, b

    if mode == 4:
        n = rng.randint(2, 14)
        a = []
        b = []
        for i in range(n):
            a.append(rng.choice([0, 1, 10**9, 10**9 - 1, rng.randint(0, 10**9)]))
            b.append(rng.choice([0, 1, 10**9, 10**9 - 1, rng.randint(0, 10**9)]))
        if n >= 3:
            a[0] = 10**9
            b[-1] = 0
            a[-1] = 0
            b[0] = 10**9
        k = _pick_k(rng, n, mode)
        return n, k, a, b

    n = rng.randint(1800, 2800)
    a = []
    b = []
    style = rng.randrange(4)
    for i in range(n):
        if style == 0:
            av = rng.randint(0, 10**9)
            bv = rng.randint(0, 10**9)
        elif style == 1:
            av = (i * 7919 + rng.randint(0, 1000)) % (10**9 + 1)
            bv = (10**9 - i * 104729 + rng.randint(0, 1000)) % (10**9 + 1)
        elif style == 2:
            av = 0 if i % 17 == 0 else (10**9 if i % 19 == 0 else rng.randint(0, 10**6))
            bv = 10**9 if i % 23 == 0 else (0 if i % 29 == 0 else rng.randint(0, 10**6))
        else:
            center = rng.randint(0, 10**9)
            av = max(0, min(10**9, center + rng.randint(-100000, 100000)))
            bv = max(0, min(10**9, center + rng.randint(-100000, 100000)))
        a.append(av)
        b.append(bv)
    k = _pick_k(rng, n, mode)
    return n, k, a, b


def gen(seed: int) -> str:
    rng = random.Random(seed)
    t = 1 + (seed % 6)
    cases = []
    for i in range(t):
        mode = (seed + 2 * i + (seed // 7)) % 6
        cases.append(_make_case(rng, mode, i, t))

    out = [str(t)]
    for n, k, a, b in cases:
        out.append(f"{n} {k}")
        out.append(" ".join(map(str, a)))
        out.append(" ".join(map(str, b)))
    return "\n".join(out) + "\n"