import random


def _case(r, n, kind, salt):
    out = []

    if kind == 0:
        pool = [
            (0, 0, 0), (0, 0, 1), (0, 0, 5), (0, 0, 6),
            (0, 0, 9), (0, 0, 11), (1, 1, 7), (1, 1, 1),
            (2, 0, 11), (0, 2, 11),
        ]
        for i in range(n):
            out.append(pool[(i * 17 + salt * 5 + i // 3) % len(pool)])
        return out

    if kind == 1:
        for i in range(n):
            x = (i * 37 + salt * 11) % 8
            y = (i * 53 + salt * 7 + i // 8) % 8
            z = (i * 5 + x + 3 * y + salt) % 12
            out.append((x, y, z))
        return out

    if kind == 2:
        centers = [
            (0, 0), (0, 1), (1, 0), (1, 1),
            (2, 2), (3, 0), (0, 3),
            (999999, 999999), (999999, 0),
            (0, 999999), (999998, 1),
        ]
        for i in range(n):
            cx, cy = centers[(i + salt) % len(centers)]
            dx = r.randrange(-5, 6)
            dy = r.randrange(-5, 6)
            x = max(0, min(999999, cx + dx))
            y = max(0, min(999999, cy + dy))
            z = (r.randrange(12) + i + salt) % 12
            out.append((x, y, z))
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
            typ = (i + salt) % 12
            if typ == 0:
                x, y = 0, t
            elif typ == 1:
                x, y = 999999, t
            elif typ == 2:
                x, y = t, 0
            elif typ == 3:
                x, y = t, 999999
            elif typ == 4:
                x, y = t, t
            elif typ == 5:
                x, y = t, 999999 - t
            elif typ == 6:
                x, y = (3 * t + 17 * i) % 1000000, t
            elif typ == 7:
                x, y = t, (5 * t + 23 * i) % 1000000
            else:
                x = (t + i * i) % 1000000
                y = (t * 7 + i * 13 + salt) % 1000000
            out.append((x, y, (i * 7 + salt) % 12))
        return out

    if kind == 5:
        for i in range(n):
            x = (i * i + 17 * i + salt * 31) % 1000000
            y = (i * i * i + 31 * i + salt * 43) % 1000000
            z = (x ^ y ^ (i * 13) ^ salt) % 12
            out.append((x, y, z))
        return out

    if kind == 6:
        for i in range(n):
            q = (i + salt) % 6
            if q == 0:
                x = i % 1000000
                y = (i // 6) % 1000000
            elif q == 1:
                x = 999999 - (i % 1000000)
                y = (i * 2 + salt) % 1000000
            elif q == 2:
                x = (i * 99991 + salt) % 1000000
                y = (i * 99991 + 1) % 1000000
            elif q == 3:
                x = (i * 123457 + salt * 17) % 1000000
                y = (x + 1) % 1000000
            elif q == 4:
                x = (i * 97 + salt) % 100
                y = (i * 193 + salt * 3) % 100
            else:
                x = r.randrange(1000000)
                y = r.randrange(1000000)
            out.append((x, y, (i + 2 * q + salt) % 12))
        return out

    for i in range(n):
        out.append((r.randrange(1000000), r.randrange(1000000), r.randrange(12)))
    return out


def gen(seed: int) -> str:
    r = random.Random(seed)
    mode = seed % 6

    if mode == 0:
        sizes = [2, 2, 12, 36, 180, 3200]
    elif mode == 1:
        sizes = [2, 10, 48, 240, 4200]
    elif mode == 2:
        sizes = [12, 80, 500, 4200]
    elif mode == 3:
        sizes = [2, 3, 7, 64, 600, 4000]
    elif mode == 4:
        sizes = [20, 120, 700, 4200]
    else:
        sizes = [2, 18, 150, 900, 4300]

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
                (0, 0, 0), (0, 0, 1), (0, 0, 5), (0, 0, 6),
                (0, 0, 9), (0, 0, 11), (1, 1, 1), (1, 1, 7),
                (0, 2, 11), (2, 0, 11), (3, 3, 4), (999999, 999999, 8),
            ]
            cases.append([base[(i * 5 + seed) % len(base)] for i in range(n)])
            continue

        if ci == 3 and n <= 100:
            special = [
                (0, 0, z) for z in range(12)
            ] + [
                (1, 0, z) for z in range(12)
            ] + [
                (0, 1, z) for z in range(12)
            ] + [
                (999999, 999999, z) for z in range(12)
            ]
            cases.append([special[(i * 7 + seed + ci) % len(special)] for i in range(n)])
            continue

        kind = (seed * 3 + ci * 5 + r.randrange(7)) % 7
        cases.append(_case(r, n, kind, seed + 19 * ci))

    lines = [str(len(cases))]
    for case in cases:
        lines.append(str(len(case)))
        lines.extend(f"{x} {y} {z}" for x, y, z in case)
    return "\n".join(lines) + "\n"