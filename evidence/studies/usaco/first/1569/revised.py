import random


def gen(seed: int) -> str:
    rng = random.Random(seed)
    cases = []

    def add(n, k, a, b):
        cases.append((n, k, a, b))

    q = seed % 8

    # Single-barn and exact-arithmetic boundary cases.
    single_choices = [
        (0, 0, 1),
        (1, 0, 1),
        (10**9, 10**9, 1),
        (10**9, 0, 10**18),
        (0, 10**9, 10**18),
        (10**9, 0, 10**9),
        (rng.randint(0, 10**9), rng.randint(0, 10**9), rng.choice([1, 2, 10**6, 10**18])),
        (rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(1, 10**18)),
    ]
    av, bv, kk = single_choices[q]
    add(1, kk, [av], [bv])

    # Small cases where the extrema are on the same barn or on different barns.
    if q % 3 == 0:
        add(
            5, 3,
            [10**9, 0, 0, 1, 2],
            [0, 10**9, 10**9, 10**9, 10**9],
        )
        add(
            4, 10**18,
            [10**9, 0, 0, 0],
            [0, 10**9, 10**9, 10**9],
        )
    elif q % 3 == 1:
        add(
            6, 7,
            [10**9, 10**9 - 1, 4, 3, 2, 1],
            [0, 1, 10**9, 10**9, 10**9, 10**9],
        )
        add(
            3, 2,
            [8, 8, 0],
            [0, 8, 8],
        )
    else:
        add(
            7, 1,
            [10**9, 10**9, 10**9, 0, 0, 0, 1],
            [0, 0, 1, 10**9, 10**9, 10**9, 2],
        )
        add(
            3, 10**18 - 1,
            [0, 10**9, 10**9],
            [10**9, 0, 10**9],
        )

    # A small irregular case with many ties and near-boundary values.
    n = 9 + (seed % 5)
    vals = [0, 1, 2, 3, 10, 10**9 - 2, 10**9 - 1, 10**9]
    a = [rng.choice(vals + [rng.randint(0, 10**9)]) for _ in range(n)]
    b = [rng.choice(vals + [rng.randint(0, 10**9)]) for _ in range(n)]
    if n >= 4:
        a[0], b[0] = 10**9, 0
        a[1], b[1] = 0, 10**9
        a[2], b[2] = 10**9 - 1, 1
        a[3], b[3] = 1, 10**9 - 1
    add(n, [1, 2, 3, 10, 10**6, 10**18][q % 6], a, b)

    # Medium structured case: alternating plateaus, arithmetic progressions,
    # and deliberately colocated high-a/low-b barns.
    n = 90 + (seed % 6) * 23
    style = (seed // 3) % 5
    a = []
    b = []
    for i in range(n):
        if style == 0:
            av = [0, 1, 10, 10**9 - 1, 10**9][i % 5]
            bv = [10**9, 0, 10**9 - 1, 1, 10][(i * 3) % 5]
        elif style == 1:
            av = (i * 7919 + 17 * seed) % (10**9 + 1)
            bv = (10**9 - i * 104729 + 31 * seed) % (10**9 + 1)
        elif style == 2:
            av = 10**9 if i % 11 == 0 else (0 if i % 13 == 0 else rng.randint(0, 100))
            bv = 0 if i % 7 == 0 else (10**9 if i % 17 == 0 else rng.randint(0, 100))
        elif style == 3:
            center = (seed * 1234567 + 400000000) % (10**9 + 1)
            av = max(0, min(10**9, center + (i - n // 2) * 12345))
            bv = max(0, min(10**9, center - (i - n // 2) * 23456))
        else:
            av = rng.choice([0, 1, 2, 10**9, 10**9 - 1, rng.randint(0, 10**9)])
            bv = rng.choice([0, 1, 2, 10**9, 10**9 - 1, rng.randint(0, 10**9)])
        a.append(av)
        b.append(bv)
    if n >= 8:
        a[4], b[4] = 10**9, 0
        a[5], b[5] = 10**9, 0
        a[6], b[6] = 0, 10**9
        a[7], b[7] = 0, 10**9
    medium_k = [
        1,
        n - 1,
        n,
        2 * n + 1,
        10**9,
        10**12,
        10**18,
    ][(seed + style) % 7]
    add(n, medium_k, a, b)

    # One larger case for performance and overflow-sensitive implementations.
    n = 1500 + (seed % 4) * 180
    style = (seed + 2) % 4
    a = [0] * n
    b = [0] * n
    for i in range(n):
        if style == 0:
            a[i] = rng.randint(0, 10**9)
            b[i] = rng.randint(0, 10**9)
        elif style == 1:
            a[i] = (i * 100003 + seed * 7919) % (10**9 + 1)
            b[i] = (10**9 - i * 99991 + seed * 104729) % (10**9 + 1)
        elif style == 2:
            a[i] = 0 if i % 19 == 0 else (10**9 if i % 23 == 0 else rng.randint(0, 10**6))
            b[i] = 10**9 if i % 29 == 0 else (0 if i % 31 == 0 else rng.randint(0, 10**6))
        else:
            base = (seed * 2718281 + i * 37) % (10**9 + 1)
            a[i] = max(0, min(10**9, base + rng.randint(-50000, 50000)))
            b[i] = max(0, min(10**9, (10**9 - base) + rng.randint(-50000, 50000)))
    a[0], b[0] = 10**9, 0
    a[1], b[1] = 10**9, 0
    a[2], b[2] = 0, 10**9
    a[3], b[3] = 0, 10**9
    large_k = [
        1,
        n // 2,
        n,
        10**6,
        10**12,
        10**18,
    ][seed % 6]
    add(n, large_k, a, b)

    out = [str(len(cases))]
    for n, k, a, b in cases:
        out.append(f"{n} {k}")
        out.append(" ".join(map(str, a)))
        out.append(" ".join(map(str, b)))
    return "\n".join(out) + "\n"