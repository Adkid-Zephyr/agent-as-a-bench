import random

def _make_perm(rng, n, style):
    if style == 0:
        return list(range(1, n + 1))
    if style == 1:
        return list(range(n, 0, -1))
    if style == 2:
        a = list(range(1, n + 1))
        rng.shuffle(a)
        return a
    if style == 3:
        return list(range(1, n + 1, 2)) + list(range(2, n + 1, 2))
    shift = rng.randrange(n) if n else 0
    return list(range(shift + 1, n + 1)) + list(range(1, shift + 1))

def _make_f(rng, n, c, mode):
    if mode == 0:
        return [1] * c
    if mode == 1:
        return [n] * c
    if mode == 2:
        return [1 if i % 2 == 0 else n for i in range(c)]
    if mode == 3:
        return [rng.randint(1, n) for _ in range(c)]
    if mode == 4:
        return [max(1, min(n, (i + 1) * n // (c + 1))) for i in range(c)]
    return [1 + (i * 7 + 3) % n for i in range(c)]

def _fallback(rng, n):
    n = min(n, 5000)
    p = list(range(1, n + 1))
    rng.shuffle(p)
    f = max(1, n // 2)
    out = [f"{n} 1", str(f), " ".join(map(str, p))]
    out.extend(["1 1"] * n)
    return "\n".join(out) + "\n"

def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 10

    if mode == 0:
        n = rng.randint(1, 9)
        c = rng.randint(1, 9)
        f = _make_f(rng, n, c, rng.randrange(6))
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for _ in range(n):
            k = rng.randint(1, c)
            vals = rng.sample(range(1, c + 1), k)
            rows.append((k, vals))

    elif mode == 1:
        n = rng.randint(3000, 7800)
        c = 1
        f = [rng.choice([1, n, max(1, n // 2)])]
        p = _make_perm(rng, n, rng.randrange(5))
        rows = [(1, [1])] * n

    elif mode == 2:
        n = rng.randint(2600, 5600)
        c = 2
        f = [rng.choice([1, n, max(1, n // 3)]),
             rng.choice([1, n, max(1, n // 2)])]
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for _ in range(n):
            x = rng.randrange(10)
            if x < 3:
                rows.append((1, [1]))
            elif x < 6:
                rows.append((1, [2]))
            else:
                rows.append((2, [1, 2]))

    elif mode == 3:
        n = rng.randint(100, 450)
        c = rng.randint(40, 400)
        f = _make_f(rng, n, c, rng.randrange(6))
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for i in range(n):
            if i % 5 == 0:
                k = 1
                vals = [i % c + 1]
            else:
                k = rng.randint(1, min(c, 15))
                vals = rng.sample(range(1, c + 1), k)
            rows.append((k, vals))

    elif mode == 4:
        n = rng.randint(1400, 1900)
        c = 20
        f = _make_f(rng, n, c, rng.randrange(6))
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for i in range(n):
            if i % 4 == 0:
                start = (i * 7) % c + 1
                k = rng.randint(1, 5)
                vals = [((start - 1 + j) % c) + 1 for j in range(k)]
            else:
                k = rng.randint(1, 10)
                vals = rng.sample(range(1, c + 1), k)
            rows.append((len(vals), vals))

    elif mode == 5:
        n = rng.randint(3600, 4300)
        c = 5
        f = [1, n, 1, max(1, n // 2), n]
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for i in range(n):
            if i % 6 == 0:
                vals = [1]
            elif i % 6 == 1:
                vals = [5]
            elif i % 6 == 2:
                vals = [1, 2, 3, 4, 5]
            else:
                k = rng.randint(1, 4)
                vals = rng.sample(range(1, 6), k)
            rows.append((len(vals), vals))

    elif mode == 6:
        n = rng.randint(4700, 5200)
        c = 100
        f = _make_f(rng, n, c, rng.randrange(6))
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for i in range(n):
            if i % 7 < 4:
                vals = [i % c + 1]
            elif i % 7 == 4:
                vals = [((i * 13) % c) + 1, ((i * 13 + 1) % c) + 1]
            else:
                k = rng.randint(1, 3)
                vals = rng.sample(range(1, c + 1), k)
            rows.append((len(vals), vals))

    elif mode == 7:
        n = rng.randint(500, 750)
        c = n
        f = _make_f(rng, n, c, rng.randrange(6))
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for i in range(n):
            k = rng.randint(8, 20)
            if i % 4 == 0:
                start = (i * 31) % c
                vals = [((start + j) % c) + 1 for j in range(k)]
            else:
                vals = rng.sample(range(1, c + 1), k)
            rows.append((k, vals))

    elif mode == 8:
        n = rng.randint(1800, 2300)
        c = 1000
        f = _make_f(rng, n, c, rng.randrange(6))
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for i in range(n):
            if i % 8 == 0:
                vals = [i % c + 1]
            elif i % 8 == 1:
                vals = [1, c]
            else:
                k = rng.randint(1, 4)
                vals = rng.sample(range(1, c + 1), k)
            rows.append((len(vals), vals))

    else:
        n = rng.randint(5600, 7000)
        c = 3
        f = [1, max(1, n // 2), n]
        p = _make_perm(rng, n, rng.randrange(5))
        rows = []
        for i in range(n):
            x = rng.randrange(12)
            if x < 3:
                vals = [1]
            elif x < 6:
                vals = [2]
            elif x < 8:
                vals = [3]
            elif x < 10:
                vals = [1, 2]
            else:
                vals = [1, 2, 3]
            rows.append((len(vals), vals))

    out = [
        f"{n} {c}",
        " ".join(map(str, f)),
        " ".join(map(str, p)),
    ]
    out.extend(str(k) + " " + " ".join(map(str, vals)) for k, vals in rows)
    result = "\n".join(out) + "\n"

    if len(result.encode()) > 100000:
        return _fallback(rng, n)
    return result
