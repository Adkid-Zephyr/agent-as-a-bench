import random

def gen(seed: int) -> str:
    rng = random.Random(seed)
    queries = []

    def add(a, b, c, d, t):
        queries.append((a, b, c, d, t))

    boundary_t = [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        11, 15, 16, 17, 31, 32, 33, 63, 64, 65,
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
        if t:
            m = t // 2
            add(max(0, m - 1), min(t, m + 1),
                max(0, m - 1), min(t, m + 1), t)

    add(0, 9, 0, 9, 9)
    add(3, 5, 4, 5, 9)
    add(4, 5, 3, 5, 9)
    add(1, 1, 3, 3, 9)
    add(0, 10**18, 0, 10**18, 10**18)

    def random_interval(t, style):
        if t == 0:
            return 0, 0
        if style == 0:
            x = rng.randrange(t + 1)
            y = rng.randrange(t + 1)
            return (x, y) if x <= y else (y, x)
        if style == 1:
            x = rng.randrange(t + 1)
            return x, x
        if style == 2:
            x = rng.randrange(t + 1)
            width = rng.randrange(min(8, t - x) + 1)
            return x, x + width
        if style == 3:
            width = rng.randrange(min(12, t) + 1)
            if rng.randrange(2):
                return 0, width
            return t - width, t
        if style == 4:
            x = rng.randrange(t + 1)
            width = rng.randrange(min(max(1, 2 * max(1, x)), t - x) + 1)
            return x, x + width
        x = rng.randrange(t + 1)
        y = rng.randrange(t + 1)
        return (x, y) if x <= y else (y, x)

    profile = seed % 7
    target = 500 + rng.randrange(1100)
    if profile == 0:
        target += 300
    elif profile == 1:
        target -= 150
    elif profile == 2:
        target += 100

    while len(queries) < target:
        mode = rng.randrange(100)

        if mode < 24:
            t = rng.randrange(101)
        elif mode < 40:
            t = rng.randrange(10**6 + 1)
        elif mode < 54:
            base = rng.choice(boundary_t)
            delta = rng.randrange(11)
            t = min(10**18, max(0, base + (delta if rng.randrange(2) else -delta)))
        elif mode < 72:
            t = rng.randrange(10**12 + 1)
        elif mode < 88:
            t = rng.randrange(10**15, 10**18 + 1)
        else:
            t = rng.choice([
                10**18, 10**18 - 1, 10**18 - 2,
                999999999999999999, 500000000000000000,
                2**60, 2**61 - 1, 2**62
            ])

        s1 = rng.randrange(6)
        s2 = rng.randrange(6)

        l1, r1 = random_interval(t, s1)
        l2, r2 = random_interval(t, s2)

        if rng.randrange(20) == 0:
            l1, r1 = 0, t
        if rng.randrange(20) == 0:
            l2, r2 = 0, t

        add(l1, r1, l2, r2, t)

    lines = ["{} {} {} {} {}".format(*q) for q in queries]
    while lines:
        body = "\n".join(lines)
        result = str(len(lines)) + "\n" + body + "\n"
        if len(result) <= 100000:
            return result
        lines.pop()

    return "1\n0 0 0 0 0\n"