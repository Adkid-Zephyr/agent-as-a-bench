import random


def gen(seed: int) -> str:
    rng = random.Random(seed)

    def identity(n):
        return list(range(1, n + 1))

    def reverse(n):
        return list(range(n, 0, -1))

    def rotate(n, s):
        s %= n
        if s == 0:
            return identity(n)
        return list(range(n - s + 1, n + 1)) + list(range(1, n - s + 1))

    def adjacent(n, parity):
        p = identity(n)
        for i in range(parity, n - 1, 2):
            p[i], p[i + 1] = p[i + 1], p[i]
        return p

    def block_reverse(n, b):
        p = identity(n)
        for l in range(0, n, b):
            p[l:l + b] = reversed(p[l:l + b])
        return p

    def block_rotate(n, b):
        p = identity(n)
        for l in range(0, n, b):
            r = min(n, l + b)
            if r - l > 1:
                p[l:r] = p[l + 1:r] + p[l:l + 1]
        return p

    def shuffled_blocks(n, b):
        p = identity(n)
        for l in range(0, n, b):
            r = min(n, l + b)
            part = p[l:r]
            rng.shuffle(part)
            p[l:r] = part
        return p

    def random_perm(n):
        p = identity(n)
        rng.shuffle(p)
        return p

    def sparse_swaps(n, count):
        p = identity(n)
        for _ in range(count):
            a = rng.randrange(n)
            b = rng.randrange(n)
            p[a], p[b] = p[b], p[a]
        return p

    def two_way(n):
        return list(range(2, n + 1, 2)) + list(range(1, n + 1, 2))

    def alternating_extremes(n):
        p = []
        lo, hi = 1, n
        while lo <= hi:
            p.append(hi)
            hi -= 1
            if lo <= hi:
                p.append(lo)
                lo += 1
        return p

    def layered(n, b):
        blocks = []
        for l in range(0, n, b):
            blocks.append(list(range(l + 1, min(n, l + b) + 1)))
        rng.shuffle(blocks)
        p = []
        for block in blocks:
            if rng.randrange(2):
                block.reverse()
            p.extend(block)
        return p

    def mixed_cycles(n, b):
        p = identity(n)
        for l in range(0, n, b):
            r = min(n, l + b)
            part = p[l:r]
            if len(part) >= 3:
                k = rng.randrange(1, len(part))
                part = part[k:] + part[:k]
            p[l:r] = part
        return p

    def make(n, kind):
        if n == 1:
            return [1]
        if kind == 0:
            return identity(n)
        if kind == 1:
            return reverse(n)
        if kind == 2:
            return rotate(n, rng.randrange(n))
        if kind == 3:
            return adjacent(n, rng.randrange(2))
        if kind == 4:
            return block_reverse(n, rng.randint(2, min(18, n)))
        if kind == 5:
            return block_rotate(n, rng.randint(2, min(18, n)))
        if kind == 6:
            return shuffled_blocks(n, rng.randint(3, min(24, n)))
        if kind == 7:
            return random_perm(n)
        if kind == 8:
            return sparse_swaps(n, max(1, n // 18))
        if kind == 9:
            return two_way(n)
        if kind == 10:
            return alternating_extremes(n)
        if kind == 11:
            return layered(n, rng.randint(2, min(20, n)))
        return mixed_cycles(n, rng.randint(3, min(25, n)))

    profile = seed % 8
    if profile == 0:
        sizes = [1, 2, 3, 7, 37, 14500]
    elif profile == 1:
        sizes = [2, 4, 8, 19, 311, 12500]
    elif profile == 2:
        sizes = [1, 5, 6, 23, 257, 14000]
    elif profile == 3:
        sizes = [3, 9, 16, 64, 503, 11500]
    elif profile == 4:
        sizes = [4, 10, 17, 101, 777, 12000]
    elif profile == 5:
        sizes = [1, 2, 11, 32, 1000, 13500]
    elif profile == 6:
        sizes = [5, 12, 25, 128, 600, 10500]
    else:
        sizes = [1, 3, 14,  forty := 40, 900, 13000]

    base = (seed * 17 + 5) % 13
    kinds = [
        (base + 0) % 13,
        (base + 3) % 13,
        (base + 6) % 13,
        (base + 9) % 13,
        (base + 1) % 13,
        (base + 4) % 13,
    ]

    cases = []
    for i, n in enumerate(sizes):
        cases.append((n, make(n, kinds[i])))

    text_len = 1
    for n, p in cases:
        text_len += len(str(n)) + 2 + sum(len(str(x)) + 1 for x in p)

    while text_len > 99000 and cases:
        n, _ = cases[-1]
        if n <= 2000:
            cases.pop()
        else:
            new_n = max(2000, int(n * 0.82))
            cases[-1] = (new_n, make(new_n, kinds[len(cases) - 1]))
        text_len = 1
        for nn, pp in cases:
            text_len += len(str(nn)) + 2 + sum(len(str(x)) + 1 for x in pp)

    out = [str(len(cases))]
    for n, p in cases:
        out.append(str(n))
        out.append(" ".join(map(str, p)))
    return "\n".join(out) + "\n"