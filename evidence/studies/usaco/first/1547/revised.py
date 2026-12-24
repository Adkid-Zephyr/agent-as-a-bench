import random

def _positions_with_gaps(rng, n, gaps, start=0):
    p = [start]
    for i in range(1, n):
        p.append(p[-1] + gaps(i - 1))
    return p

def _make_input(n, d, positions, kinds):
    return str(n) + " " + str(d) + "\n" + "".join(
        str(x) + " " + str(t) + "\n" for x, t in zip(positions, kinds)
    )

def gen(seed: int) -> str:
    rng = random.Random(seed)
    mode = seed % 16

    if mode == 0:
        n = 1
        d = rng.choice([0, 1, 10, 10**9])
        positions = [rng.randrange(0, 20)]
        kinds = [rng.randrange(2)]

    elif mode == 1:
        n = rng.randint(2, 12)
        d = rng.randint(0, 25)
        positions = []
        x = rng.randint(0, 5)
        for _ in range(n):
            positions.append(x)
            x += rng.randint(1, 8)
        kinds = [((i + seed) % 2) for i in range(n)]

    elif mode == 2:
        n = rng.randint(40, 180)
        d = 0
        positions = []
        x = rng.randint(0, 20)
        for _ in range(n):
            positions.append(x)
            x += rng.randint(1, 40)
        kinds = [rng.randrange(2) for _ in range(n)]

    elif mode == 3:
        n = rng.randint(80, 700)
        d = rng.randint(0, 10**9)
        positions = []
        x = rng.randint(0, 100)
        for _ in range(n):
            positions.append(x)
            x += rng.randint(1, 1000)
        kinds = [1] * n

    elif mode == 4:
        n = rng.randint(80, 700)
        d = rng.randint(0, 10**9)
        positions = []
        x = rng.randint(0, 100)
        for _ in range(n):
            positions.append(x)
            x += rng.randint(1, 1000)
        kinds = [0] * n

    elif mode == 5:
        n = rng.randint(180, 550)
        d = rng.randint(2, 20)
        positions = [rng.randint(0, 10)]
        for i in range(1, n):
            r = i % 12
            if r in (0, 5):
                gap = max(1, d - 1)
            elif r in (1, 6):
                gap = d
            elif r in (2, 7):
                gap = d + 1
            elif r in (3, 8):
                gap = 1
            else:
                gap = rng.randint(1, d + 4)
            positions.append(positions[-1] + gap)
        kinds = [1 if i % 9 in (0, 1, 4) else 0 for i in range(n)]

    elif mode == 6:
        n = rng.randint(300, 900)
        d = rng.randint(1, 100)
        positions = []
        x = rng.randint(0, 50)
        while len(positions) < n:
            block = rng.randint(3, 35)
            close = rng.randint(1, max(1, d // 2 + 1))
            for _ in range(min(block, n - len(positions))):
                positions.append(x)
                x += close if rng.random() < 0.8 else rng.randint(1, max(2, d + 2))
            x += rng.randint(d + 1, d * 8 + 20)
        kinds = []
        while len(kinds) < n:
            value = rng.randrange(2)
            run = rng.randint(1, 45)
            kinds.extend([value] * min(run, n - len(kinds)))

    elif mode == 7:
        n = rng.randint(1000, 1900)
        d = rng.randint(1, 90)
        positions = [rng.randint(0, 100)]
        for i in range(1, n):
            r = i % 17
            if r in (0, 1, 2):
                gap = 1
            elif r in (3, 4, 5):
                gap = d
            elif r in (6, 7, 8):
                gap = d + 1
            elif r == 9:
                gap = max(1, d - 1)
            else:
                gap = rng.randint(1, 2 * d + 15)
            positions.append(positions[-1] + gap)
        kinds = []
        for i in range(n):
            if i % 23 in (0, 1, 7, 8, 15):
                kinds.append(1)
            elif i % 23 in (2, 3, 4):
                kinds.append(0)
            else:
                kinds.append(1 if rng.random() < 0.48 else 0)

    elif mode == 8:
        n = rng.randint(250, 700)
        d = rng.choice([0, 1, 2, 10, 100000, 10**9])
        positions = [rng.randint(0, 10000)]
        for i in range(1, n):
            if i % 19 == 0:
                gap = rng.randint(50000, 100000)
            else:
                gap = rng.randint(1, 30)
            positions.append(positions[-1] + gap)
        kinds = [1 if rng.random() < 0.3 else 0 for _ in range(n)]

    elif mode == 9:
        n = rng.randint(4300, 5000)
        d = rng.randint(1, 140)
        positions = [rng.randint(0, 1000)]
        for i in range(1, n):
            if i % 29 in (0, 1, 2, 3):
                gap = 1
            elif i % 29 in (7, 8, 9):
                gap = d
            elif i % 29 in (14, 15):
                gap = d + 1
            else:
                gap = rng.randint(1, 45)
            positions.append(positions[-1] + gap)
        kinds = [1 if i % 11 in (0, 1, 2, 6) else 0 for i in range(n)]

    elif mode == 10:
        n = rng.randint(2200, 4000)
        d = rng.randint(1, 3500)
        positions = [rng.randint(0, 100)]
        for i in range(1, n):
            if i % 31 in (0, 1):
                gap = max(1, d - rng.randint(0, min(d - 1, 4)))
            elif i % 31 in (2, 3):
                gap = d + rng.randint(0, 4)
            elif i % 31 == 4:
                gap = rng.randint(1, 3)
            else:
                gap = rng.randint(1, 250)
            positions.append(positions[-1] + gap)
        kinds = [1 if rng.random() < 0.28 else 0 for _ in range(n)]

    elif mode == 11:
        n = rng.randint(1800, 3600)
        d = 10**9
        positions = [rng.randint(0, 1000)]
        for _ in range(1, n):
            positions.append(positions[-1] + rng.randint(1, 100000))
        kinds = [1 if rng.random() < 0.5 else 0 for _ in range(n)]

    elif mode == 12:
        n = rng.randint(500, 1400)
        d = rng.randint(5, 150)
        positions = []
        x = rng.randint(0, 20)
        while len(positions) < n:
            cluster = rng.randint(5, 25)
            for _ in range(min(cluster, n - len(positions))):
                positions.append(x)
                x += rng.randint(1, max(2, d // 3))
            x += rng.randint(d * 2, d * 12 + 1)
        kinds = []
        for i in range(n):
            if i % 37 < 5:
                kinds.append(1)
            elif i % 37 < 13:
                kinds.append(0)
            else:
                kinds.append(rng.randrange(2))

    elif mode == 13:
        n = rng.randint(700, 1800)
        d = rng.randint(0, 500)
        positions = [rng.randint(0, 50)]
        for i in range(1, n):
            positions.append(positions[-1] + rng.randint(1, 20))
        kinds = [0] * n
        for i in range(0, n, rng.randint(17, 31)):
            kinds[i] = 1
        if n > 3:
            kinds[1] = 0
            kinds[2] = 1

    elif mode == 14:
        n = rng.randint(100, 500)
        d = rng.randint(1, 1000)
        positions = [rng.randint(0, 100)]
        for i in range(1, n):
            choice = rng.randrange(10)
            if choice < 3:
                gap = 1
            elif choice < 5:
                gap = d
            elif choice < 7:
                gap = d + 1
            elif choice == 7:
                gap = max(1, d - 1)
            else:
                gap = rng.randint(1, 2 * d + 20)
            positions.append(positions[-1] + gap)
        kinds = []
        for i in range(n):
            if i % 16 in (0, 5, 6):
                kinds.append(1)
            elif i % 16 in (1, 2, 3):
                kinds.append(0)
            else:
                kinds.append(rng.randrange(2))

    else:
        n = rng.randint(2500, 4800)
        d = rng.choice([1, 3, 7, 31, 127, 1000])
        positions = [rng.randint(0, 1000)]
        for i in range(1, n):
            if i % 64 == 0:
                gap = d + 1
            elif i % 64 == 1:
                gap = 1
            elif i % 64 == 2:
                gap = max(1, d - 1)
            else:
                gap = rng.randint(1, 100)
            positions.append(positions[-1] + gap)
        kinds = []
        for i in range(n):
            r = i % 64
            if r in (0, 1, 2, 10, 11, 32):
                kinds.append(1)
            elif r in (3, 4, 5, 6, 7):
                kinds.append(0)
            else:
                kinds.append(1 if rng.random() < 0.52 else 0)

    if positions[-1] > 10**9:
        step = max(1, 10**9 // max(1, positions[-1]))
        positions = [x * step for x in positions]
        for i in range(1, len(positions)):
            if positions[i] <= positions[i - 1]:
                positions[i] = positions[i - 1] + 1
        if positions[-1] > 10**9:
            positions = list(range(len(positions)))

    return _make_input(n, d, positions, kinds)
