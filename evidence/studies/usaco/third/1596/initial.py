import random


def _make_case(r, n, kind, salt):
    fixed = [
        (0, 0, 0),
        (1, 1, 7),
        (0, 0, 6),
        (0, 0, 1),
        (0, 0, 5),
        (0, 0, 9),
        (0, 2, 11),
        (1, 1, 1),
        (2, 0, 11),
    ]
    out = []

    if kind == 0:
        pool = [
            (0, 0, 0),
            (0, 0, 6),
            (0, 0, 11),
            (1, 0, 1),
            (0, 1, 7),
            (1, 1, 5),
        ]
        for i in range(n):
            out.append(pool[(i * 7 + salt) % len(pool)])
        return out

    if kind == 1:
        for i in range(n):
            x = (i * 37 + salt) % 23
            y = (i * 19 + i // 23 + salt * 3) % 23
            z = (i * 5 + x + 2 * y + salt) % 12
            out.append((x, y, z))
        return out

    if kind == 2:
        centers = [
            (0, 0),
            (1, 1),
            (2, 0),
            (0, 2),
            (999999, 999999),
            (999998, 0),
        ]
        for i in range(n):
            cx, cy = centers[(i + salt) % len(centers)]
            dx = r.randrange(-3, 4)
            dy = r.randrange(-3, 4)
            x = max(0, min(999999, cx + dx))
            y = max(0, min(999999, cy + dy))
            out.append((x, y, r.randrange(12)))
        return out

    if kind == 3:
        for i in range(n):
            x = r.randrange(1000000)
            y = r.randrange(1000000)
            z = r.randrange(12)
            out.append((x, y, z))
        return out

    if kind == 4:
        for i in range(n):
            t = (i * 7919 + salt * 104729) % 1000000
            mode = i % 8
            if mode == 0:
                x, y = 0, t
            elif mode == 1:
                x, y = 999999, t
            elif mode == 2:
                x, y = t, 0
            elif mode == 3:
                x, y = t, 999999
            elif mode == 4:
                x = y = t
            elif mode == 5:
                x, y = t, 999999 - t
            else:
                x = (t + i) % 1000000
                y = (3 * t + 17 * i) % 1000000
            out.append((x, y, (i + salt) % 12))
        return out

    if kind == 5:
        for i in range(n):
            x = (i * i + 17 * i + salt) % 1000000
            y = (i * i * i + 31 * i + 3 * salt) % 1000000
            z = ((x ^ y ^ (i * 13) ^ salt) % 12)
            out.append((x, y, z))
        return out

    for i in range(n):
        out.append((r.randrange(1000000), r.randrange(1000000), r.randrange(12)))
    return out


def gen(seed: int) -> str:
    r = random.Random(seed)
    mode = seed % 6

    if mode == 0:
        sizes = [2, 2, 12, 25, 120, 5000]
    elif mode == 1:
        sizes = [2, 10, 40, 300, 4500]
    elif mode == 2:
        sizes = [20, 80, 600, 5000]
    elif mode == 3:
        sizes = [100, 1000, 4500]
    elif mode == 4:
        sizes = [2, 3, 7, 60, 700, 6000]
    else:
        sizes = [2, 15, 150, 1200, 5200]

    cases = []
    for ci, n in enumerate(sizes):
        if ci == 0 and n == 2:
            cases.append([(0, 0, 0), (0, 0, 0)])
            continue

        if ci == 1 and n == 2:
            cases.append([(0, 0, 0), (1, 1, 7)])
            continue

        if ci == 2 and n <= 20:
            base = [
                (0, 0, 0),
                (0, 0, 6),
                (0, 0, 1),
                (0, 0, 5),
                (0, 0, 9),
                (0, 2, 11),
                (1, 1, 1),
                (2, 0, 11),
            ]
            arr = [base[i % len(base)] for i in range(n)]
            cases.append(arr)
            continue

        kind = (seed + ci * 3 + r.randrange(6)) % 6
        cases.append(_make_case(r, n, kind, seed + ci))

    lines = [str(len(cases))]
    for case in cases:
        lines.append(str(len(case)))
        lines.extend("%d %d %d" % p for p in case)
    return "\n".join(lines) + "\n"