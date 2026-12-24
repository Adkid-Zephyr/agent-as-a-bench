import random

def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 12

    def perm(n, style):
        if n <= 1:
            return list(range(1, n + 1))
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
        if style == 4:
            q = rng.randrange(n)
            return list(range(q + 1, n + 1)) + list(range(1, q + 1))
        a = list(range(1, n + 1))
        a.sort(key=lambda x: ((x * 37 + seed) % (n + 1), -x))
        return a

    def capacities(n, c, typ):
        if typ == 0:
            return [1] * c
        if typ == 1:
            return [n] * c
        if typ == 2:
            return [1 if i % 2 == 0 else n for i in range(c)]
        if typ == 3:
            return [rng.randint(1, n) for _ in range(c)]
        if typ == 4:
            return [max(1, min(n, (i + 1) * n // (c + 1))) for i in range(c)]
        if typ == 5:
            return [1 + ((i * 17 + 5) % n) for i in range(c)]
        return [n if i % 3 == 0 else max(1, n // 2) for i in range(c)]

    rows = []

    if mode == 0:
        n = rng.randint(1, 15)
        c = rng.randint(1, 15)
        f = capacities(n, c, rng.randrange(7))
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = (i + seed) % 7
            if t == 0:
                vals = [1]
            elif t == 1:
                vals = [c]
            elif t == 2:
                vals = list(range(1, c + 1))
            elif t == 3:
                vals = [((i * 3) % c) + 1]
            elif t == 4:
                vals = [1, c] if c > 1 else [1]
            else:
                k = rng.randint(1, c)
                vals = rng.sample(range(1, c + 1), k)
            rows.append(vals)

    elif mode == 1:
        n = rng.randint(5000, 8500)
        c = 1
        f = [rng.choice([1, n, max(1, n // 2), rng.randint(1, n)])]
        p = perm(n, rng.randrange(6))
        rows = [[1]] * n

    elif mode == 2:
        n = rng.randint(2500, 6000)
        c = 2
        f = [
            rng.choice([1, 2, max(1, n // 3), n]),
            rng.choice([1, 2, max(1, n // 2), n]),
        ]
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = (i * 11 + seed) % 10
            if t < 3:
                rows.append([1])
            elif t < 6:
                rows.append([2])
            elif t < 8:
                rows.append([1, 2])
            else:
                rows.append([1] if i % 2 else [2])

    elif mode == 3:
        n = rng.randint(250, 700)
        c = rng.randint(30, 500)
        f = capacities(n, c, rng.randrange(7))
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = i % 8
            if t == 0:
                rows.append([(i % c) + 1])
            elif t == 1:
                rows.append([((i * 7) % c) + 1])
            elif t == 2:
                a = (i * 5) % c
                rows.append([a + 1, ((a + 1) % c) + 1])
            elif t == 3:
                a = (i * 13) % c
                b = min(c, a + 5)
                rows.append(list(range(a + 1, b + 1)))
            else:
                k = rng.randint(1, min(c, 12))
                rows.append(rng.sample(range(1, c + 1), k))

    elif mode == 4:
        n = rng.randint(900, 1800)
        c = rng.randint(8, 30)
        f = [1 if i % 2 == 0 else n for i in range(c)]
        p = perm(n, rng.randrange(6))
        for i in range(n):
            if i % 6 == 0:
                rows.append([1])
            elif i % 6 == 1:
                rows.append([c])
            elif i % 6 == 2:
                rows.append(list(range(1, c + 1)))
            elif i % 6 == 3:
                a = (i * 3) % c
                rows.append([a + 1, ((a + 1) % c) + 1])
            else:
                k = rng.randint(1, min(c, 8))
                rows.append(rng.sample(range(1, c + 1), k))

    elif mode == 5:
        n = rng.randint(3000, 5200)
        c = 5
        f = [1, n, 1, max(1, n // 2), n]
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = i % 10
            if t == 0:
                rows.append([1])
            elif t == 1:
                rows.append([5])
            elif t == 2:
                rows.append([1, 2, 3, 4, 5])
            elif t == 3:
                rows.append([1, 3])
            elif t == 4:
                rows.append([2, 4])
            elif t == 5:
                rows.append([3, 5])
            else:
                k = rng.randint(1, 4)
                rows.append(rng.sample(range(1, 6), k))

    elif mode == 6:
        n = rng.randint(4200, 6500)
        c = rng.randint(40, 130)
        f = capacities(n, c, rng.randrange(7))
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = i % 9
            if t < 5:
                rows.append([(i % c) + 1])
            elif t == 5:
                a = (i * 13) % c
                rows.append([a + 1, ((a + 1) % c) + 1])
            elif t == 6:
                rows.append([1, c])
            else:
                k = rng.randint(1, 4)
                rows.append(rng.sample(range(1, c + 1), k))

    elif mode == 7:
        n = rng.randint(450, 850)
        c = n
        f = capacities(n, c, rng.randrange(7))
        p = perm(n, rng.randrange(6))
        for i in range(n):
            if i % 5 == 0:
                rows.append([i + 1])
            elif i % 5 == 1:
                rows.append([1, i + 1])
            elif i % 5 == 2:
                a = (i * 19) % c
                rows.append([a + 1, ((a + 1) % c) + 1, ((a + 2) % c) + 1])
            else:
                k = rng.randint(2, min(10, c))
                rows.append(rng.sample(range(1, c + 1), k))

    elif mode == 8:
        n = rng.randint(1600, 2600)
        c = rng.randint(500, 1200)
        f = capacities(n, c, rng.randrange(7))
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = i % 10
            if t == 0:
                rows.append([(i % c) + 1])
            elif t == 1:
                rows.append([1, c])
            elif t == 2:
                rows.append([((i * 31) % c) + 1])
            else:
                k = rng.randint(1, 4)
                rows.append(rng.sample(range(1, c + 1), k))

    elif mode == 9:
        n = rng.randint(1000, 2400)
        c = rng.randint(2, 12)
        f = capacities(n, c, rng.randrange(7))
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = rng.randrange(20)
            if t < 4:
                rows.append([1])
            elif t < 8:
                rows.append([c])
            elif t < 12:
                rows.append(list(range(1, c + 1)))
            else:
                k = rng.randint(1, c)
                rows.append(rng.sample(range(1, c + 1), k))

    elif mode == 10:
        n = rng.randint(5500, 7800)
        c = 3
        f = [1, max(1, n // 2), n]
        p = perm(n, rng.randrange(6))
        for i in range(n):
            t = (i * 7 + seed) % 12
            if t < 3:
                rows.append([1])
            elif t < 6:
                rows.append([2])
            elif t < 8:
                rows.append([3])
            elif t < 10:
                rows.append([1, 2])
            else:
                rows.append([1, 2, 3])

    else:
        n = rng.randint(1, 25)
        c = rng.randint(1, 25)
        f = capacities(n, c, rng.randrange(7))
        p = perm(n, rng.randrange(6))
        for i in range(n):
            if i == 0:
                rows.append([1])
            elif i == n - 1:
                rows.append([c])
            elif i % 4 == 0:
                rows.append(list(range(1, c + 1)))
            else:
                k = rng.randint(1, c)
                rows.append(rng.sample(range(1, c + 1), k))

    out = [
        f"{n} {c}",
        " ".join(map(str, f)),
        " ".join(map(str, p)),
    ]
    out.extend(str(len(v)) + " " + " ".join(map(str, v)) for v in rows)
    result = "\n".join(out) + "\n"

    if len(result.encode()) > 100000:
        rows = [[(i % c) + 1] for i in range(n)]
        out = [
            f"{n} {c}",
            " ".join(map(str, f)),
            " ".join(map(str, p)),
        ]
        out.extend("1 " + str(v[0]) for v in rows)
        result = "\n".join(out) + "\n"

    return result
