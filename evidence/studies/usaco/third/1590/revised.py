import random


def _queries(rng, q, costs, mode):
    n = len(costs)
    pref = [0]
    for x in costs:
        pref.append(pref[-1] + x)

    special = [1, 2, 3, 10**9, 10**9 + 1, 10**18]
    for i in range(1, min(n, 80) + 1):
        special.append(costs[i - 1])
        special.append(pref[i])
        if pref[i] > 1:
            special.append(pref[i] - 1)
        if pref[i] < 10**18:
            special.append(pref[i] + 1)

    ans = []
    for i in range(q):
        typ = (i + mode * 3) % 13
        if typ == 0:
            t = 1
        elif typ == 1:
            t = 2
        elif typ == 2:
            t = special[rng.randrange(len(special))]
        elif typ == 3:
            t = pref[rng.randrange(1, n + 1)]
        elif typ == 4:
            j = rng.randrange(1, n + 1)
            t = pref[j] + rng.choice([-2, -1, 0, 1, 2])
        elif typ == 5:
            t = rng.randrange(1, 100)
        elif typ == 6:
            t = rng.randrange(1, 10**5)
        elif typ == 7:
            t = rng.randrange(1, 10**10)
        elif typ == 8:
            t = rng.randrange(1, 10**15)
        elif typ == 9:
            t = 10**18
        elif typ == 10:
            t = min(10**18, max(1, costs[i % n] + rng.randrange(-3, 4)))
        elif typ == 11:
            t = min(10**18, max(1, pref[rng.randrange(1, n + 1)] +
                                  rng.randrange(0, 10000)))
        else:
            t = rng.randrange(1, 10**18 + 1)
        ans.append(str(max(1, min(10**18, t))))
    return ans


def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 12

    if mode == 0:
        n = rng.randint(2, 10)
        h = rng.randint(1, n - 1)
        patterns = [
            [1 if i % 2 == 0 else 10**9 for i in range(n)],
            [10**9 if i % 3 == 0 else rng.randint(1, 12) for i in range(n)],
            [1, 2, 3, 10, 10**9][:n],
        ]
        costs = patterns[rng.randrange(len(patterns))]
        if len(costs) < n:
            costs += [rng.randint(1, 30) for _ in range(n - len(costs))]
        win_type = rng.randrange(5)
        if win_type == 0:
            wins = [1]
        elif win_type == 1:
            wins = [n]
        elif win_type == 2:
            wins = list(range(1, n + 1))
        elif win_type == 3:
            wins = list(range(1, n + 1, 2))
        else:
            wins = sorted(rng.sample(range(1, n + 1), rng.randint(1, n)))
        q = 260

    elif mode == 1:
        n = rng.randint(35, 100)
        h = 1
        costs = []
        for i in range(n):
            r = i % 10
            if r == 0:
                costs.append(1)
            elif r == 1:
                costs.append(2)
            elif r == 2:
                costs.append(10**9)
            elif r == 3:
                costs.append(999999999)
            else:
                costs.append(rng.randint(3, 35))
        wins = sorted(set([1, n] + [i for i in range(2, n + 1)
                                    if i % 5 == 0]))
        q = 420

    elif mode == 2:
        n = rng.randint(80, 180)
        h = n - 1
        costs = [1 + (seed * 7919 + i * 104729) % 10**9
                 for i in range(n)]
        choice = rng.randrange(4)
        if choice == 0:
            wins = list(range(1, n + 1))
        elif choice == 1:
            wins = [1]
        elif choice == 2:
            wins = [n]
        else:
            wins = sorted(set([1, n] + [i for i in range(1, n + 1)
                                        if i % 11 == 0]))
        q = 500

    elif mode == 3:
        n = rng.randint(450, 900)
        h = rng.randint(1, n - 1)
        costs = []
        for i in range(n):
            b = (i // 9) % 6
            if b == 0:
                costs.append(1 + i % 4)
            elif b == 1:
                costs.append(10**9 - i % 1000)
            elif b == 2:
                costs.append(50 + (i * 37) % 500)
            elif b == 3:
                costs.append(1000 + (i * 123) % 9000)
            elif b == 4:
                costs.append(10 + rng.randrange(100))
            else:
                costs.append(rng.randrange(1, 10**6))
        wins = sorted(set(
            [1, h, h + 1, n] +
            [i for i in range(1, n + 1)
             if i % 17 == 0 or i % 61 == 0]
        ))
        q = 700

    elif mode == 4:
        n = 1800
        h = rng.choice([1, 2, 17, n // 2, n - 2])
        costs = [1 if i % 2 == 0 else 10**9 for i in range(n)]
        wins = sorted(set(
            [1, 2, h, h + 1, n] +
            [i for i in range(1, n + 1) if i % 23 == 0]
        ))
        q = 1200

    elif mode == 5:
        n = rng.randint(4300, 6500)
        h = rng.randint(1, n - 1)
        costs = []
        for i in range(n):
            r = i % 12
            if r == 0:
                costs.append(1)
            elif r == 1:
                costs.append(2)
            elif r == 2:
                costs.append(3)
            elif r == 3:
                costs.append(999)
            elif r == 4:
                costs.append(1000)
            elif r == 5:
                costs.append(10**9)
            else:
                costs.append(5 + (i * 123457 + seed) % 200000)
        wins = sorted(set(
            [1, h, h + 1, n] +
            [i for i in range(1, n + 1)
             if i % 29 == 0 or i % 131 == 0 or i % 997 == 0]
        ))
        q = 2200

    elif mode == 6:
        n = rng.randint(2400, 4300)
        h = rng.randint(1, n - 1)
        costs = [rng.randint(1, 10**9) for _ in range(n)]
        style = rng.randrange(4)
        if style == 0:
            wins = sorted(rng.sample(range(1, n + 1), max(1, n // 10)))
        elif style == 1:
            wins = sorted(set([1, n] + [i for i in range(1, n + 1)
                                        if i % 37 == 0]))
        elif style == 2:
            wins = list(range(1, n + 1))
        else:
            wins = [rng.randint(1, n)]
        q = 1300

    elif mode == 7:
        n = rng.randint(90, 260)
        h = rng.randint(1, n - 1)
        costs = []
        for i in range(n):
            if i % 7 in (0, 1):
                costs.append(1)
            elif i % 7 == 2:
                costs.append(2)
            elif i % 7 == 3:
                costs.append(10**9)
            elif i % 7 == 4:
                costs.append(10**9 - 1)
            else:
                costs.append(100000 + (i * 17) % 100000)
        wins = sorted(set(
            [1, h, h + 1, n] +
            [i for i in range(1, n + 1) if i % 7 in (2, 3)]
        ))
        q = 650

    elif mode == 8:
        n = rng.randint(2, 20)
        h = rng.randint(1, n - 1)
        costs = [rng.choice([1, 2, 3, 4, 10, 10**9])
                 for _ in range(n)]
        wins = sorted(rng.sample(range(1, n + 1), rng.randint(1, n)))
        q = 360

    elif mode == 9:
        n = rng.randint(6500, 8000)
        h = 1
        costs = []
        for i in range(n):
            if i % 4 == 0:
                costs.append(1)
            elif i % 4 == 1:
                costs.append(10**9)
            elif i % 4 == 2:
                costs.append(2)
            else:
                costs.append(7 + (i * 991) % 10000)
        wins = sorted(set([1, n] + [i for i in range(1, n + 1)
                                    if i % 19 == 0]))
        q = 1700

    elif mode == 10:
        n = rng.randint(300, 700)
        h = rng.randint(1, n - 1)
        costs = [1 + (i * i * 97 + seed * 31) % 5000
                 for i in range(n)]
        wins = list(range(1, n + 1))
        q = 800

    else:
        n = rng.randint(120, 350)
        h = rng.randint(1, n - 1)
        costs = [rng.randint(1, 20) if i % 8 else 10**9
                 for i in range(n)]
        wins = sorted(set(
            [1, h, h + 1, n] +
            [i for i in range(1, n + 1) if i % 2 == 0]
        ))
        q = 600

    queries = _queries(rng, q, costs, mode)
    return "\n".join([
        f"{n} {h}",
        " ".join(map(str, costs)),
        str(len(wins)),
        " ".join(map(str, wins)),
        str(q),
        "\n".join(queries),
    ]) + "\n"