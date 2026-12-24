import random

def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 12

    if mode == 0:
        n = 1
        initial = [1]
        q = 900
    elif mode == 1:
        n = 3
        initial = [1, 1, 1]
        q = 1200
    elif mode == 2:
        n = rng.randint(4, 18)
        typ = seed % 5
        if typ == 0:
            initial = [1] * n
        elif typ == 1:
            initial = [1 if j % 2 == 0 else 2 for j in range(n)]
        elif typ == 2:
            initial = [j + 1 for j in range(n)]
        elif typ == 3:
            initial = [10**9 if j % 4 == 0 else 1 for j in range(n)]
        else:
            initial = [rng.randint(1, 12) for _ in range(n)]
        q = 1500
    elif mode == 3:
        n = rng.randint(80, 500)
        typ = rng.randrange(6)
        if typ == 0:
            initial = [1] * n
        elif typ == 1:
            initial = [1 + (j % 4) for j in range(n)]
        elif typ == 2:
            initial = [10**9 if j % 19 == 0 else 1 for j in range(n)]
        elif typ == 3:
            initial = [rng.randint(1, 1000) for _ in range(n)]
        elif typ == 4:
            initial = [1 if (j & (j - 1)) == 0 else 7 for j in range(n)]
        else:
            initial = [1 if j % 9 else 10**9 for j in range(n)]
        q = 2200
    elif mode == 4:
        n = 2200
        initial = [1] * n
        for j in range(0, n, 13):
            initial[j] = 2
        q = 2200
    elif mode == 5:
        n = 7000
        initial = [1] * n
        q = 1500
    elif mode == 6:
        n = 12000
        initial = [1 if j % 7 else 2 for j in range(n)]
        q = 1200
    elif mode == 7:
        n = 2300
        initial = [rng.randint(1, 10**9) for _ in range(n)]
        q = 1700
    elif mode == 8:
        n = 12
        initial = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]
        q = 1800
    elif mode == 9:
        n = 5000
        initial = [
            10**9 if j % 101 == 0 else (j % 9 + 1)
            for j in range(n)
        ]
        q = 1300
    elif mode == 10:
        n = 8
        initial = [1, 10**9, 1, 10**9, 2, 999999999, 3, 10**9]
        q = 1500
    else:
        n = rng.randint(20, 180)
        initial = [rng.randint(1, 10**6) for _ in range(n)]
        q = 1800

    current = initial[:]

    bit = [0] * (n + 1)

    def bit_add(pos, delta):
        pos += 1
        while pos <= n:
            bit[pos] += delta
            pos += pos & -pos

    def bit_sum(pos):
        pos += 1
        ans = 0
        while pos:
            ans += bit[pos]
            pos -= pos & -pos
        return ans

    for j, x in enumerate(current):
        bit_add(j, x)

    queries = []

    for k in range(q):
        if mode in (0, 1, 2, 8, 10):
            if k % 13 == 0:
                idx = 0
            elif k % 17 == 0:
                idx = n - 1
            else:
                idx = rng.randrange(n)
        else:
            r = rng.random()
            if r < 0.24:
                idx = 0
            elif r < 0.44:
                idx = n - 1
            elif r < 0.68:
                idx = min(n - 1, k % min(n, 32))
            else:
                idx = rng.randrange(n)

        old = current[idx]

        if mode == 0:
            vals = [1, 2, 3, 10**9, old]
            v = vals[k % len(vals)]
        elif mode == 1:
            vals = [1, 2, 3, 10**9]
            v = vals[(3 * k + seed) % len(vals)]
        elif mode == 2 and k % 7 == 0:
            v = [1, 2, 10, 10**9][(k // 7) % 4]
        elif mode in (5, 6):
            v = 2 if k % 5 == 0 else 1
        elif mode == 10:
            v = [1, 2, 999999999, 10**9][k % 4]
        else:
            r = rng.random()
            if r < 0.16:
                v = 1
            elif r < 0.30:
                v = 10**9
            elif r < 0.43:
                v = old
            else:
                v = rng.randint(1, 10**9)

        if v != old:
            current[idx] = v
            bit_add(idx, v - old)

        prefix = bit_sum(idx)

        if mode == 0:
            choices = [
                1, 2, 3, 4, 5,
                max(1, v - 1), v, v + 1,
                10**9, 10**18
            ]
            t = choices[k % len(choices)]
        elif mode == 1:
            choices = [
                1, 2, 3, 4, 5, 6, 7, 8,
                prefix - 1, prefix, prefix + 1,
                2 * prefix, 3 * prefix,
                10**18 - 1, 10**18
            ]
            t = choices[k % len(choices)]
        elif mode in (2, 8, 10):
            choices = [
                1, 2, 3, 4, 5, 7, 10,
                max(1, prefix - 1), prefix, prefix + 1,
                2 * prefix, 5 * prefix,
                10**6, 10**12, 10**18
            ]
            t = choices[k % len(choices)]
        elif mode in (5, 6, 9):
            if k % 19 == 0:
                t = 10**18
            elif k % 11 == 0:
                t = max(1, prefix - 1)
            elif k % 13 == 0:
                t = prefix
            elif k % 17 == 0:
                t = prefix + 1
            else:
                t = rng.randint(1, 10**6)
        elif mode == 7:
            if k % 23 == 0:
                t = 10**18
            elif k % 7 == 0:
                t = prefix
            else:
                t = rng.randint(1, 10**12)
        else:
            r = rng.random()
            if r < 0.16:
                t = 10**18
            elif r < 0.31:
                t = prefix
            elif r < 0.43:
                t = max(1, prefix - 1)
            elif r < 0.55:
                t = prefix + 1
            else:
                t = rng.randint(1, 10**9)

        if t < 1:
            t = 1
        elif t > 10**18:
            t = 10**18

        queries.append((idx + 1, v, t))

    def render(limit):
        out = [
            str(n),
            " ".join(map(str, initial)),
            str(limit),
        ]
        out.extend(
            f"{i} {v} {t}" for i, v, t in queries[:limit]
        )
        return "\n".join(out) + "\n"

    count = len(queries)
    text = render(count)
    while len(text) > 99000 and count > 1:
        count = max(1, count - max(1, count // 20))
        text = render(count)

    return text
