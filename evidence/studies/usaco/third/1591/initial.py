import random

def _make_case(rng, mode):
    if mode == 0:
        n = 1
        a = [1]
        q = 500
    elif mode == 1:
        n = 3
        a = [1, 1, 1]
        q = 700
    elif mode == 2:
        n = rng.randint(5, 30)
        patterns = [
            [1] * n,
            [1 if i % 2 == 0 else 2 for i in range(n)],
            [i + 1 for i in range(n)],
            [10**9 if i % 5 == 0 else 1 for i in range(n)],
            [rng.randint(1, 8) for _ in range(n)],
        ]
        a = patterns[rng.randrange(len(patterns))]
        q = 1100
    elif mode == 3:
        n = rng.randint(400, 1200)
        typ = rng.randrange(5)
        if typ == 0:
            a = [1] * n
        elif typ == 1:
            a = [1 + (i % 3) for i in range(n)]
        elif typ == 2:
            a = [10**9 if i % 17 == 0 else 1 for i in range(n)]
        elif typ == 3:
            a = [rng.randint(1, 1000) for _ in range(n)]
        else:
            a = [1 if (i & (i - 1)) == 0 else 7 for i in range(n)]
        q = 2600
    elif mode == 4:
        n = 4500
        a = [1] * n
        for i in range(0, n, 11):
            a[i] = 2
        q = 2500
    elif mode == 5:
        n = 18000
        a = [1] * n
        q = 1400
    elif mode == 6:
        n = 25000
        a = [1 if i % 7 else 2 for i in range(n)]
        q = 1300
    elif mode == 7:
        n = 3200
        a = [rng.randint(1, 10**9) for _ in range(n)]
        q = 3200
    elif mode == 8:
        n = 12
        a = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]
        q = 4700
    elif mode == 9:
        n = 9000
        a = [10**9 if i % 101 == 0 else (i % 9 + 1) for i in range(n)]
        q = 2600
    elif mode == 10:
        n = 8
        a = [1, 10**9, 1, 10**9, 2, 999999999, 3, 10**9]
        q = 1700
    else:
        n = rng.randint(80, 500)
        a = [rng.randint(1, 10**6) for _ in range(n)]
        q = 2300

    queries = []
    for k in range(q):
        if mode in (0, 1, 2, 8, 10):
            choices = list(range(n))
            if k % 9 == 0:
                i = 0
            elif k % 11 == 0:
                i = n - 1
            else:
                i = rng.choice(choices)
        else:
            r = rng.random()
            if r < 0.28:
                i = 0
            elif r < 0.48:
                i = n - 1
            elif r < 0.72:
                i = min(n - 1, k % max(1, min(n, 20)))
            else:
                i = rng.randrange(n)

        if mode == 0:
            vals = [1, 2, 3, 10**9]
            v = vals[k % len(vals)] if k % 4 != 3 else rng.choice(vals)
        elif mode == 1:
            vals = [1, 2, 3, 10**9]
            v = vals[(k * 3) % len(vals)]
        elif mode in (5, 6):
            v = 1 if k % 5 else 2
        elif mode == 10:
            v = [1, 2, 10**9, 999999999][k % 4]
        else:
            r = rng.random()
            if r < 0.18:
                v = 1
            elif r < 0.30:
                v = 10**9
            elif r < 0.42:
                v = a[i]
            else:
                v = rng.randint(1, 10**9)

        a[i] = v

        if n <= 1200:
            pref = sum(a[:i + 1])
        else:
            pref = (i + 1) * (1 + (k % 3))

        if mode == 0:
            t = v + (k % 8) - 2
            if t < 1:
                t = 1
        elif mode == 1:
            options = [
                1, 2, 3, 4, 5, 6, 7, 8,
                pref, pref + 1, 2 * pref, 3 * pref,
                10**18, 10**18 - 1
            ]
            t = options[k % len(options)]
        elif mode in (5, 6, 9):
            if k % 17 == 0:
                t = 10**18
            elif k % 13 == 0:
                t = 10**18 - k
            else:
                t = rng.randint(1, 10**5)
        elif mode == 7:
            if k % 19 == 0:
                t = 10**18
            else:
                t = rng.randint(1, 10**12)
        elif mode == 8:
            options = [
                1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                pref, pref + 1, 2 * pref, 3 * pref,
                10**6, 10**12, 10**18
            ]
            t = options[k % len(options)]
        else:
            r = rng.random()
            if r < 0.18:
                t = 10**18
            elif r < 0.35:
                t = pref
            elif r < 0.48:
                t = max(1, pref - 1)
            else:
                t = rng.randint(1, 10**9)

        if t < 1:
            t = 1
        if t > 10**18:
            t = 10**18
        queries.append((i + 1, v, t))

    def render(qs):
        out = [str(n), " ".join(map(str, a)), str(len(qs))]
        out.extend(f"{i} {v} {t}" for i, v, t in qs)
        return "\n".join(out) + "\n"

    text = render(queries)
    while len(text) > 99000 and len(queries) > 1:
        queries.pop()
        text = render(queries)
    return text

def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 12
    return _make_case(rng, mode)