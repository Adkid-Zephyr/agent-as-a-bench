import random


def _make_queries(rng, q, costs, mode):
    n = len(costs)
    pref = [0]
    for x in costs:
        pref.append(pref[-1] + x)
    out = []
    for i in range(q):
        typ = (i + mode) % 9
        if typ == 0:
            t = 1
        elif typ == 1:
            t = min(10**18, max(1, costs[i % n]))
        elif typ == 2:
            j = rng.randrange(1, n + 1)
            t = min(10**18, max(1, pref[j]))
        elif typ == 3:
            t = 10**18
        elif typ == 4:
            t = rng.randrange(1, 100)
        elif typ == 5:
            t = rng.randrange(1, 10**6)
        elif typ == 6:
            t = rng.randrange(1, 10**12)
        elif typ == 7:
            t = min(10**18, max(1, pref[rng.randrange(1, n + 1)] + rng.randrange(0, 1000)))
        else:
            t = rng.randrange(1, 10**18 + 1)
        out.append(str(t))
    return out


def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 8

    if mode == 0:
        n = 2 + rng.randrange(11)
        h = 1 + rng.randrange(n - 1)
        costs = []
        for i in range(n):
            if i % 5 == 0:
                costs.append(1)
            elif i % 5 == 1:
                costs.append(10**9)
            else:
                costs.append(rng.randrange(1, 30))
        k = 1 + rng.randrange(n)
        wins = sorted(rng.sample(range(1, n + 1), k))
        q = 20 + rng.randrange(31)

    elif mode == 1:
        n = 30 + rng.randrange(71)
        h = 1
        costs = []
        for i in range(n):
            if i % 6 == 0:
                costs.append(1)
            elif i % 6 == 1:
                costs.append(2)
            elif i % 6 == 2:
                costs.append(10**9)
            else:
                costs.append(3 + rng.randrange(20))
        wins = sorted(set([1, n] + [i for i in range(2, n + 1) if i % 7 == 0]))
        k = len(wins)
        q = 100 + rng.randrange(101)

    elif mode == 2:
        n = 100 + rng.randrange(101)
        h = n - 1
        costs = [1 + (i * 7919 + seed) % 10**9 for i in range(n)]
        wins = list(range(1, n + 1))
        k = n
        q = 150 + rng.randrange(101)

    elif mode == 3:
        n = 300 + rng.randrange(401)
        h = 1 + rng.randrange(n // 3)
        costs = []
        for i in range(n):
            block = i // 11
            if block % 4 == 0:
                costs.append(1 + (i % 3))
            elif block % 4 == 1:
                costs.append(10**9 - (i % 100))
            elif block % 4 == 2:
                costs.append(100 + (i * 37) % 900)
            else:
                costs.append(rng.randrange(1, 10**6))
        wins = sorted(set(
            [1, h, h + 1, n] +
            [i for i in range(1, n + 1) if i % 53 == 0]
        ))
        k = len(wins)
        q = 400 + rng.randrange(301)

    elif mode == 4:
        n = 900
        h = 17
        costs = [1 if i % 2 == 0 else 10**9 for i in range(n)]
        wins = sorted(set(
            [1, 2, h, h + 1, n] +
            [i for i in range(1, n + 1) if i % 19 == 0]
        ))
        k = len(wins)
        q = 900

    elif mode == 5:
        n = 6000
        h = 1 + rng.randrange(n - 1)
        costs = []
        for i in range(n):
            typ = i % 8
            if typ == 0:
                costs.append(1)
            elif typ == 1:
                costs.append(2)
            elif typ == 2:
                costs.append(999)
            elif typ == 3:
                costs.append(1000)
            elif typ == 4:
                costs.append(10**9)
            else:
                costs.append(10 + (i * 123457 + seed) % 100000)
        wins = sorted(set(
            [1, h, h + 1, n] +
            [i for i in range(1, n + 1) if i % 29 == 0 or i % 131 == 0]
        ))
        k = len(wins)
        q = 3500

    elif mode == 6:
        n = 1800 + rng.randrange(1201)
        h = 1 + rng.randrange(n - 1)
        costs = [rng.randrange(1, 10**9 + 1) for _ in range(n)]
        wins = sorted(rng.sample(range(1, n + 1), max(1, n // 8)))
        k = len(wins)
        q = 1200 + rng.randrange(801)

    else:
        n = 2 + rng.randrange(8)
        h = 1
        costs = [10**9 if i % 2 else 1 for i in range(n)]
        wins = [1, n] if n > 2 else [1]
        k = len(wins)
        q = 80
        query_values = [1, 2, 10**9, 10**9 + 1, 10**18]
        queries = [str(query_values[i % len(query_values)]) for i in range(q)]

    if mode != 7:
        queries = _make_queries(rng, q, costs, mode)

    lines = [
        f"{n} {h}",
        " ".join(map(str, costs)),
        str(k),
        " ".join(map(str, wins)),
        str(q),
        "\n".join(queries),
    ]
    return "\n".join(lines) + "\n"