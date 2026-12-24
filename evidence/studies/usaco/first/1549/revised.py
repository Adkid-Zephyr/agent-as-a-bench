import random

def gen(seed: int) -> str:
    rng = random.Random(seed)
    queries = []

    MAX_T = 10**18

    def add(l1, r1, l2, r2, t):
        queries.append((l1, r1, l2, r2, t))

    boundary_t = [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
        15, 16, 17, 31, 32, 33, 63, 64, 65,
        99, 100, 127, 128, 129, 255, 256, 257,
        999, 1000, 1023, 1024, 1025,
        10**6, 10**6 + 1, 10**12, 10**12 + 1,
        10**18 - 2, 10**18 - 1, 10**18
    ]

    for t in boundary_t:
        add(0, t, 0, t, t)
        add(0, 0, 0, 0, t)
        add(t, t, t, t, t)
        add(0, 0, t, t, t)
        add(t, t, 0, 0, t)
        if t > 0:
            m = t // 2
            a = max(0, m - 1)
            b = min(t, m + 1)
            add(a, b, a, b, t)

    add(0, 9, 0, 9, 9)
    add(3, 5, 4, 5, 9)
    add(4, 5, 3, 5, 9)
    add(1, 1, 3, 3, 9)
    add(0, MAX_T, 0, MAX_T, MAX_T)

    def interval(t, kind):
        if t == 0:
            return 0, 0

        if kind == 0:
            a = rng.randrange(t + 1)
            b = rng.randrange(t + 1)
            return (a, b) if a <= b else (b, a)

        if kind == 1:
            a = rng.randrange(t + 1)
            return a, a

        if kind == 2:
            a = rng.randrange(t + 1)
            w = rng.randrange(min(t - a, 12) + 1)
            return a, a + w

        if kind == 3:
            w = rng.randrange(min(t, 16) + 1)
            if rng.randrange(2):
                return 0, w
            return t - w, t

        if kind == 4:
            a = rng.randrange(t + 1)
            max_w = min(t - a, 2 * max(1, a))
            w = rng.randrange(max_w + 1)
            return a, a + w

        if kind == 5:
            w = rng.randrange(min(t, 1000) + 1)
            a = rng.randrange(t - w + 1)
            return a, a + w

        a = rng.randrange(t + 1)
        b = rng.randrange(t + 1)
        return (a, b) if a <= b else (b, a)

    profile = seed % 8
    if profile == 0:
        target = 1800
    elif profile == 1:
        target = 700
    elif profile == 2:
        target = 1100
    elif profile == 3:
        target = 1500
    elif profile == 4:
        target = 900
    elif profile == 5:
        target = 1300
    elif profile == 6:
        target = 500
    else:
        target = 1700

    special_ts = [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9,
        10, 15, 16, 31, 32, 63, 64, 127, 128,
        255, 256, 1023, 1024, 10**6, 10**12,
        10**18 - 3, 10**18 - 2, 10**18 - 1, 10**18
    ]

    while len(queries) < target:
        mode = rng.randrange(100)

        if mode < 18:
            t = rng.randrange(101)
        elif mode < 32:
            t = rng.randrange(10**6 + 1)
        elif mode < 47:
            t = rng.randrange(10**12 + 1)
        elif mode < 62:
            t = rng.choice(special_ts)
        elif mode < 78:
            base = rng.choice(special_ts)
            delta = rng.randrange(0, 33)
            if rng.randrange(2):
                t = min(MAX_T, base + delta)
            else:
                t = max(0, base - delta)
        elif mode < 92:
            t = rng.randrange(10**15, MAX_T + 1)
        else:
            t = rng.choice([
                MAX_T,
                MAX_T - 1,
                MAX_T - 2,
                500_000_000_000_000_000,
                2**60,
                2**61,
                2**62 - 1
            ])

        k1 = rng.randrange(7)
        k2 = rng.randrange(7)
        l1, r1 = interval(t, k1)
        l2, r2 = interval(t, k2)

        if rng.randrange(18) == 0:
            l1, r1 = 0, t
        if rng.randrange(18) == 0:
            l2, r2 = 0, t
        if rng.randrange(20) == 0:
            x = rng.randrange(t + 1)
            l1 = r1 = x
        if rng.randrange(20) == 0:
            x = rng.randrange(t + 1)
            l2 = r2 = x

        add(l1, r1, l2, r2, t)

    lines = ["{} {} {} {} {}".format(*q) for q in queries]
    while lines:
        result = str(len(lines)) + "\n" + "\n".join(lines) + "\n"
        if len(result) <= 100000:
            return result
        lines.pop()

    return "1\n0 0 0 0 0\n"