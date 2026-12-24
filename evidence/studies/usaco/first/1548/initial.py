import random

def _case(rng, n, kind):
    rows = []
    if kind == 0:
        base = [
            (1, 0, 0), (0, 1, 0), (0, 0, 1),
            (1, 1, 0), (0, 1, 1), (1, 0, 1),
            (1, 1, 1), (2, 1, 1), (1, 2, 1), (1, 1, 2),
            (10**9, 0, 0), (0, 10**9, 0), (0, 0, 10**9),
        ]
        for i in range(n):
            rows.append(base[i % len(base)])
    elif kind == 1:
        for _ in range(n):
            a = rng.randrange(21)
            b = rng.randrange(21)
            c = rng.randrange(21)
            if a + b + c == 0:
                a = 1
            rows.append((a, b, c))
    elif kind == 2:
        for _ in range(n):
            a = rng.randrange(10**9 + 1)
            b = rng.randrange(10**9 + 1)
            c = rng.randrange(10**9 + 1)
            if a + b + c == 0:
                a = 1
            rows.append((a, b, c))
    elif kind == 3:
        for _ in range(n):
            x = rng.randrange(1, 1000001)
            y = rng.randrange(1, 1000001)
            z = rng.randrange(1, 1000001)
            k = rng.randrange(1, 501)
            da = rng.choice((-2, -1, 0, 0, 0, 1, 2))
            db = rng.choice((-2, -1, 0, 0, 0, 1, 2))
            dc = rng.choice((-2, -1, 0, 0, 0, 1, 2))
            rows.append((x * k + da, y * k + db, z * k + dc))
    elif kind == 4:
        patterns = [
            (10**9, 1, 1), (1, 10**9, 1), (1, 1, 10**9),
            (10**9, 10**9 - 1, 1),
            (1, 10**9, 10**9 - 1),
            (10**9 - 1, 1, 10**9),
            (500000000, 500000000, 1),
            (1, 500000000, 500000000),
            (500000000, 1, 500000000),
        ]
        for i in range(n):
            p = patterns[i % len(patterns)]
            if i % 7 == 0:
                rows.append((p[0], p[1], p[2]))
            else:
                d = rng.randrange(1000)
                rows.append((
                    max(0, p[0] - d),
                    max(0, p[1] - rng.randrange(1000)),
                    max(0, p[2] - rng.randrange(1000)),
                ))
    elif kind == 5:
        patterns = [
            (1, 0, 0), (0, 1, 0), (0, 0, 1),
            (1, 1, 0), (0, 1, 1), (1, 0, 1),
            (1, 1, 1), (2, 3, 5), (5, 2, 3),
            (3, 5, 2), (999999999, 1, 0),
            (0, 999999999, 1), (1, 0, 999999999),
        ]
        for _ in range(n):
            p = patterns[rng.randrange(len(patterns))]
            scale = rng.choice((1, 1, 1, 2, 10, 100, 1000000))
            rows.append(tuple(min(10**9, x * scale) for x in p))
    elif kind == 6:
        for i in range(n):
            t = i % 12
            if t < 3:
                rows.append(((i + 1) * 100000000, 0, 0))
            elif t < 6:
                rows.append((0, (i + 1) * 70000000, 0))
            elif t < 9:
                rows.append((0, 0, (i + 1) * 80000000))
            elif t == 9:
                rows.append((rng.randrange(1, 1000), 0, rng.randrange(1, 1000)))
            elif t == 10:
                rows.append((0, rng.randrange(1, 1000), rng.randrange(1, 1000)))
            else:
                rows.append((rng.randrange(1, 1000), rng.randrange(1, 1000), 0))
    else:
        for _ in range(n):
            s = rng.randrange(1, 10**9 + 1)
            a = rng.randrange(s + 1)
            b = rng.randrange(s - a + 1)
            c = s - a - b
            rows.append((a, b, c))
    return rows

def gen(seed: int) -> str:
    rng = random.Random(seed)
    t = 1 + seed % 6
    total = 0
    sizes = []
    budget = 2700
    for i in range(t):
        if i == 0:
            n = min(2500, budget - 3 * (t - 1))
            if n < 3:
                n = 3
        else:
            left = t - i - 1
            hi = min(360, budget - total - 3 * left)
            n = rng.randint(3, max(3, hi))
        sizes.append(n)
        total += n
    out = [str(t)]
    for i, n in enumerate(sizes):
        kind = (seed * 3 + i * 5 + rng.randrange(8)) % 8
        if i == 0 and n > 1000:
            kind = (seed + i) % 8
        rows = _case(rng, n, kind)
        out.append(str(n))
        out.extend(f"{a} {b} {c}" for a, b, c in rows)
    return "\n".join(out) + "\n"