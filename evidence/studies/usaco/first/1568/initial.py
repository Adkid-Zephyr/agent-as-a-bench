import random

def _format_case(a):
    return str(len(a)) + "\n" + " ".join(map(str, a)) + "\n"

def gen(seed: int) -> str:
    r = random.Random(seed)
    mode = seed % 12

    if mode == 0:
        sizes = [1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 20, 31]
        n = sizes[(seed // 12) % len(sizes)]
        kind = (seed // 7) % 4
        if kind == 0:
            a = [1] * n
        elif kind == 1:
            a = [(i % max(1, min(4, n))) + 1 for i in range(n)]
        elif kind == 2:
            a = list(range(1, n + 1))
            r.shuffle(a)
        else:
            a = [r.randint(1, n) for _ in range(n)]
        return _format_case(a)

    if mode == 1:
        n = 36000 + r.randrange(7000)
        value = 1 + r.randrange(min(n, 5))
        return _format_case([value] * n)

    if mode == 2:
        n = 32000 + r.randrange(7000)
        k = 2 + r.randrange(5)
        pattern = list(range(1, k + 1))
        r.shuffle(pattern)
        shift = r.randrange(k)
        a = [pattern[(i + shift) % k] for i in range(n)]
        if r.random() < 0.5:
            a.reverse()
        return _format_case(a)

    if mode == 3:
        n = 10500 + r.randrange(3000)
        a = list(range(1, n + 1))
        r.shuffle(a)
        if seed % 3 == 0:
            a = a[n // 3:] + a[:n // 3]
        return _format_case(a)

    if mode == 4:
        n = 18000 + r.randrange(5000)
        k = 4 + r.randrange(18)
        a = []
        while len(a) < n:
            value = 1 + r.randrange(k)
            run = 1 + r.randrange(1 + min(900, n - len(a)))
            a.extend([value] * run)
        return _format_case(a[:n])

    if mode == 5:
        n = 35000 + r.randrange(4500)
        k = 3 + r.randrange(14)
        weights = [1 + r.randrange(20) for _ in range(k)]
        total = sum(weights)
        a = []
        for _ in range(n):
            x = r.randrange(total)
            s = 0
            for v, w in enumerate(weights, 1):
                s += w
                if x < s:
                    a.append(v)
                    break
        return _format_case(a)

    if mode == 6:
        n = 10500 + r.randrange(3000)
        a = [r.randint(1, n) for _ in range(n)]
        if n >= 8:
            for i in range(0, n, max(1, n // 17)):
                a[i] = 1 + (i * 7919) % n
        return _format_case(a)

    if mode == 7:
        n = 33000 + r.randrange(5000)
        k = 8 + r.randrange(45)
        a = [1] * n
        positions = set()
        for t in range(k):
            if t % 4 == 0:
                pos = (t * (n - 1)) // max(1, k - 1)
            elif t % 4 == 1:
                pos = n - 1 - (t * (n - 1)) // max(1, k - 1)
            else:
                pos = r.randrange(n)
            while pos in positions:
                pos = r.randrange(n)
            positions.add(pos)
            a[pos] = t + 2
        return _format_case(a)

    if mode == 8:
        m = 7000 + r.randrange(2200)
        a = []
        for value in range(1, m + 1):
            a.append(value)
            a.append(value)
        r.shuffle(a)
        return _format_case(a)

    if mode == 9:
        n = 27000 + r.randrange(5000)
        k = 7 + r.randrange(25)
        pattern = list(range(1, k + 1))
        r.shuffle(pattern)
        phase = r.randrange(k)
        a = [pattern[(i + phase) % k] for i in range(n)]
        noise = max(1, n // 80)
        for _ in range(noise):
            p = r.randrange(n)
            a[p] = 1 + r.randrange(k)
        return _format_case(a)

    if mode == 10:
        n = 21000 + r.randrange(5000)
        half = (n + 1) // 2
        k = 5 + r.randrange(30)
        left = [1 + r.randrange(k) for _ in range(half)]
        if n % 2:
            a = left + left[-2::-1]
        else:
            a = left + left[::-1]
        return _format_case(a)

    if mode == 11:
        n = 39000 + r.randrange(5000)
        k = 20 + r.randrange(80)
        a = []
        for i in range(n):
            block = (i // (1 + (i * 17) % 113)) % k
            value = 1 + (block + (i * i + 3 * i) % 7) % k
            a.append(value)
        if seed % 2:
            a = a[::-1]
        return _format_case(a)

    return _format_case([1])