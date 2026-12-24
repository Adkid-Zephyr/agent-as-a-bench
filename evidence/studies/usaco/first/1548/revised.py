import random

def _make_case(rng, n, kind):
    rows = []

    if kind == 0:
        base = [
            (1, 0, 0), (0, 1, 0), (0, 0, 1),
            (1, 1, 0), (0, 1, 1), (1, 0, 1),
            (1, 1, 1), (2, 1, 1), (1, 2, 1), (1, 1, 2),
            (10**9, 0, 0), (0, 10**9, 0), (0, 0, 10**9),
            (10**9, 1, 0), (0, 10**9, 1), (1, 0, 10**9),
        ]
        for i in range(n):
            rows.append(base[i % len(base)])

    elif kind == 1:
        for _ in range(n):
            a = rng.randrange(31)
            b = rng.randrange(31)
            c = rng.randrange(31)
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
            x = rng.randrange(1, 1_000_001)
            y = rng.randrange(1, 1_000_001)
            z = rng.randrange(1, 1_000_001)
            k = rng.randrange(1, 701)
            da = rng.randrange(-20, 21)
            db = rng.randrange(-20, 21)
            dc = rng.randrange(-20, 21)
            a = max(0, min(10**9, x * k + da))
            b = max(0, min(10**9, y * k + db))
            c = max(0, min(10**9, z * k + dc))
            if a + b + c == 0:
                a = 1
            rows.append((a, b, c))

    elif kind == 4:
        patterns = [
            (10**9, 1, 1),
            (1, 10**9, 1),
            (1, 1, 10**9),
            (10**9, 10**9 - 1, 1),
            (1, 10**9, 10**9 - 1),
            (10**9 - 1, 1, 10**9),
            (500_000_000, 500_000_000, 1),
            (1, 500_000_000, 500_000_000),
            (500_000_000, 1, 500_000_000),
            (333_333_333, 333_333_333, 333_333_334),
        ]
        for i in range(n):
            p = patterns[i % len(patterns)]
            if i % 9 == 0:
                rows.append(p)
            else:
                a = max(0, p[0] - rng.randrange(1001))
                b = max(0, p[1] - rng.randrange(1001))
                c = max(0, p[2] - rng.randrange(1001))
                if a + b + c == 0:
                    a = 1
                rows.append((a, b, c))

    elif kind == 5:
        patterns = [
            (1, 0, 0), (0, 1, 0), (0, 0, 1),
            (1, 1, 0), (0, 1, 1), (1, 0, 1),
            (1, 1, 1), (2, 3, 5), (5, 2, 3),
            (3, 5, 2), (999_999_999, 1, 0),
            (0, 999_999_999, 1), (1, 0, 999_999_999),
        ]
        for _ in range(n):
            a, b, c = patterns[rng.randrange(len(patterns))]
            scale = rng.choice((1, 1, 1, 2, 3, 10, 100, 1000))
            rows.append((
                min(10**9, a * scale),
                min(10**9, b * scale),
                min(10**9, c * scale),
            ))

    elif kind == 6:
        for i in range(n):
            typ = i % 15
            if typ < 3:
                rows.append(((i % 10 + 1) * 90_000_000, 0, 0))
            elif typ < 6:
                rows.append((0, (i % 10 + 1) * 80_000_000, 0))
            elif typ < 9:
                rows.append((0, 0, (i % 10 + 1) * 70_000_000))
            elif typ == 9:
                rows.append((rng.randrange(1, 2000), 0, rng.randrange(1, 2000)))
            elif typ == 10:
                rows.append((0, rng.randrange(1, 2000), rng.randrange(1, 2000)))
            elif typ == 11:
                rows.append((rng.randrange(1, 2000), rng.randrange(1, 2000), 0))
            elif typ == 12:
                rows.append((rng.randrange(1, 1000), 1, 1))
            elif typ == 13:
                rows.append((1, rng.randrange(1, 1000), 1))
            else:
                rows.append((1, 1, rng.randrange(1, 1000)))

    else:
        for _ in range(n):
            total = rng.randrange(1, 10**9 + 1)
            a = rng.randrange(total + 1)
            b = rng.randrange(total - a + 1)
            c = total - a - b
            rows.append((a, b, c))

    return rows


def gen(seed: int) -> str:
    rng = random.Random(seed)

    t = 1 + seed % 6
    budget = 2600

    sizes = []
    remaining = budget

    if t == 1:
        sizes.append(rng.randint(1500, 2300))
    else:
        first = rng.randint(1500, min(2100, remaining - 3 * (t - 1)))
        sizes.append(first)
        remaining -= first
        for i in range(1, t):
            left = t - i
            if i == t - 1:
                n = remaining
            else:
                low = 3
                high = min(420, remaining - 3 * (left - 1))
                n = rng.randint(low, max(low, high))
            sizes.append(n)
            remaining -= n

    out = [str(t)]

    for i, n in enumerate(sizes):
        if n <= 8:
            kind = (seed + i) % 8
        else:
            kind = (seed * 5 + i * 7 + rng.randrange(8)) % 8

        rows = _make_case(rng, n, kind)
        out.append(str(n))
        out.extend(f"{a} {b} {c}" for a, b, c in rows)

    return "\n".join(out) + "\n"