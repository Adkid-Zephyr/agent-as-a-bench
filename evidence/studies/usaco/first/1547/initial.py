import random

def _make_positions(rng, n, mode):
    if mode == 0:
        return [rng.randrange(0, 20) if n == 1 else i * 2 for i in range(n)]
    if mode == 1:
        p = []
        x = rng.randrange(0, 5)
        for _ in range(n):
            p.append(x)
            x += rng.randint(1, 8)
        return p
    if mode == 2:
        p = []
        x = rng.randrange(0, 10)
        for _ in range(n):
            p.append(x)
            x += rng.randint(1, 30)
        return p
    if mode == 3:
        p = []
        x = rng.randrange(0, 10)
        for _ in range(n):
            p.append(x)
            x += rng.randint(1, 100)
        return p
    if mode == 4:
        p = []
        x = rng.randrange(0, 10)
        for _ in range(n):
            p.append(x)
            x += rng.randint(1, 100)
        return p
    if mode == 5:
        d = 10
        p = [0]
        for i in range(1, n):
            if i % 5 == 0:
                p.append(p[-1] + d)
            elif i % 5 == 1:
                p.append(p[-1] + d + 1)
            else:
                p.append(p[-1] + 1)
        return p
    if mode == 6:
        p = []
        x = rng.randrange(0, 20)
        for _ in range(n):
            p.append(x)
            x += rng.randint(1, 15)
        return p
    if mode == 7:
        p = []
        x = rng.randrange(0, 1000)
        for _ in range(n):
            p.append(x)
            x += rng.randint(1, 25)
        return p
    if mode == 8:
        p = []
        x = rng.randrange(0, 10000)
        for _ in range(n):
            p.append(x)
            x += rng.randint(100000, 500000)
        return p
    if mode == 9:
        p = []
        x = rng.randrange(0, 100)
        for i in range(n):
            p.append(x)
            x += 1 + (rng.randrange(8) == 0) * rng.randint(1, 30)
        return p
    if mode == 10:
        p = []
        x = rng.randrange(0, 100)
        left = n
        while left:
            block = min(left, rng.randint(2, 25))
            for _ in range(block):
                p.append(x)
                x += rng.randint(1, 4)
            x += rng.randint(1000, 20000)
            left -= block
        return p
    p = []
    x = rng.randrange(0, 1000)
    for _ in range(n):
        p.append(x)
        x += rng.randint(1, 100000)
    return p

def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 12

    if mode == 0:
        n = 1
        d = rng.choice([0, 1, 10**9])
        kinds = [rng.randrange(2)]
    elif mode == 1:
        n = rng.randint(2, 14)
        d = rng.randint(0, 15)
        kinds = [rng.randrange(2) for _ in range(n)]
    elif mode == 2:
        n = rng.randint(20, 120)
        d = 0
        kinds = [rng.randrange(2) for _ in range(n)]
    elif mode == 3:
        n = rng.randint(30, 250)
        d = rng.randint(0, 10**9)
        kinds = [1] * n
    elif mode == 4:
        n = rng.randint(30, 250)
        d = rng.randint(0, 10**9)
        kinds = [0] * n
    elif mode == 5:
        n = rng.randint(80, 300)
        d = 10
        kinds = [1 if i % 7 in (0, 1, 4) else 0 for i in range(n)]
    elif mode == 6:
        n = rng.randint(250, 700)
        d = rng.randint(0, 80)
        kinds = []
        while len(kinds) < n:
            value = rng.randrange(2)
            run = rng.randint(1, 30)
            kinds.extend([value] * min(run, n - len(kinds)))
    elif mode == 7:
        n = rng.randint(700, 1400)
        d = rng.randint(0, 180)
        kinds = [1 if rng.random() < rng.uniform(0.15, 0.85) else 0
                 for _ in range(n)]
    elif mode == 8:
        n = rng.randint(250, 600)
        d = rng.choice([0, 1, 10, 10**5, 10**9])
        kinds = [1 if rng.random() < 0.3 else 0 for _ in range(n)]
    elif mode == 9:
        n = rng.randint(3000, 5000)
        d = rng.randint(1, 120)
        kinds = [1 if (i % 11 in (0, 1, 2, 6)) else 0 for i in range(n)]
    elif mode == 10:
        n = rng.randint(1600, 3200)
        d = rng.randint(0, 3000)
        kinds = []
        for _ in range(n):
            r = rng.random()
            kinds.append(1 if r < 0.28 else 0)
    else:
        n = rng.randint(1800, 3600)
        d = 10**9
        kinds = [1 if rng.random() < 0.5 else 0 for _ in range(n)]

    positions = _make_positions(rng, n, mode)
    if positions[-1] > 10**9:
        scale = 10**9 // max(1, positions[-1])
        if scale < 1:
            scale = 1
        positions = [x * scale for x in positions]
        for i in range(1, n):
            if positions[i] <= positions[i - 1]:
                positions[i] = positions[i - 1] + 1
        if positions[-1] > 10**9:
            positions = list(range(n))

    out = [f"{n} {d}\n"]
    out.extend(f"{p} {o}\n" for p, o in zip(positions, kinds))
    return "".join(out)
