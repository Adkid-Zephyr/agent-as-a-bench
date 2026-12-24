import random

def _format_case(a):
    return str(len(a)) + "\n" + " ".join(map(str, a)) + "\n"

def gen(seed: int) -> str:
    r = random.Random(seed)
    mode = seed % 12

    if mode == 0:
        choices = [
            [1],
            [1, 1],
            [1, 2],
            [1, 2, 1],
            [1, 2, 3],
            [1, 2, 1, 2],
            [1, 2, 3, 2, 1],
            [1, 1, 2, 1, 3, 2],
        ]
        if seed % 3 == 0:
            a = choices[(seed // 12) % len(choices)]
        else:
            n = 8 + (seed * 37) % 190
            kind = (seed // 5) % 6
            if kind == 0:
                a = [1] * n
            elif kind == 1:
                a = [(i % 2) + 1 for i in range(n)]
            elif kind == 2:
                a = [(i % 5) + 1 for i in range(n)]
            elif kind == 3:
                a = list(range(1, n + 1))
                r.shuffle(a)
            elif kind == 4:
                a = []
                while len(a) < n:
                    v = 1 + r.randrange(6)
                    a.extend([v] * (1 + r.randrange(8)))
                a = a[:n]
            else:
                a = [1 + r.randrange(max(2, n // 3)) for _ in range(n)]
        return _format_case(a)

    if mode == 1:
        n = 26000 + r.randrange(3500)
        v = 1 + r.randrange(4)
        return _format_case([v] * n)

    if mode == 2:
        n = 24000 + r.randrange(5000)
        k = 2 + r.randrange(4)
        pattern = list(range(1, k + 1))
        r.shuffle(pattern)
        a = [pattern[(i + r.randrange(k)) % k] for i in range(n)]
        if seed & 1:
            a.reverse()
        return _format_case(a)

    if mode == 3:
        n = 8500 + r.randrange(3000)
        a = list(range(1, n + 1))
        r.shuffle(a)
        if seed % 4 == 0:
            cut = r.randrange(n)
            a = a[cut:] + a[:cut]
        return _format_case(a)

    if mode == 4:
        n = 17000 + r.randrange(5500)
        k = 3 + r.randrange(14)
        a = []
        while len(a) < n:
            v = 1 + r.randrange(k)
            run = 1 + r.randrange(1 + min(1200, n - len(a)))
            a.extend([v] * run)
        return _format_case(a[:n])

    if mode == 5:
        n = 21000 + r.randrange(5000)
        k = 5 + r.randrange(22)
        weights = [1 + r.randrange(35) for _ in range(k)]
        total = sum(weights)
        prefix = []
        s = 0
        for w in weights:
            s += w
            prefix.append(s)
        a = []
        for _ in range(n):
            x = r.randrange(total)
            lo, hi = 0, k - 1
            while lo < hi:
                mid = (lo + hi) // 2
                if x < prefix[mid]:
                    hi = mid
                else:
                    lo = mid + 1
            a.append(lo + 1)
        return _format_case(a)

    if mode == 6:
        n = 15000 + r.randrange(4500)
        k = 25 + r.randrange(100)
        a = [1] * n
        used = set()
        for value in range(2, k + 1):
            if r.randrange(4) == 0:
                pos = (value * 7919 + seed * 104729) % n
            else:
                pos = r.randrange(n)
            while pos in used:
                pos = (pos + 1) % n
            used.add(pos)
            a[pos] = value
        if seed & 1:
            a = a[::-1]
        return _format_case(a)

    if mode == 7:
        m = 5200 + r.randrange(1800)
        a = list(range(1, m + 1)) * 2
        r.shuffle(a)
        if seed % 3 == 0:
            a = a[m // 2:] + a[:m // 2]
        return _format_case(a)

    if mode == 8:
        n = 19000 + r.randrange(4500)
        k = 8 + r.randrange(18)
        a = []
        block = 0
        while len(a) < n:
            length = 20 + r.randrange(700)
            value = 1 + ((block * block + 3 * block + seed) % k)
            a.extend([value] * length)
            if block % 5 == 2:
                a.extend([1 + r.randrange(k) for _ in range(1 + r.randrange(8))])
            block += 1
        a = a[:n]
        if seed & 1:
            a.reverse()
        return _format_case(a)

    if mode == 9:
        n = 13500 + r.randrange(3500)
        k = 2 + r.randrange(9)
        a = [1] * n
        intervals = []
        for value in range(2, k + 1):
            left = r.randrange(n)
            width = 100 + r.randrange(max(101, n // 3))
            right = min(n, left + width)
            intervals.append((left, right, value))
        for left, right, value in intervals:
            for i in range(left, right):
                if r.randrange(5) != 0:
                    a[i] = value
        return _format_case(a)

    if mode == 10:
        n = 9500 + r.randrange(2300)
        a = list(range(1, n + 1))
        r.shuffle(a)
        edits = 20 + r.randrange(180)
        for _ in range(edits):
            p = r.randrange(n)
            q = r.randrange(n)
            a[p] = a[q]
        if seed % 3 == 1:
            a[0] = 1
            a[-1] = n
        return _format_case(a)

    n = 23500 + r.randrange(4500)
    k = 35 + r.randrange(90)
    a = []
    for i in range(n):
        x = (i * i + 17 * i + seed * 13) % k
        if i % 97 == 0:
            x = (x + i // 97) % k
        a.append(x + 1)
    if seed % 2:
        a = a[::-1]
    return _format_case(a)