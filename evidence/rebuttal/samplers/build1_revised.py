import random

def G(seed):
    r = random.Random(seed)
    values = [
        '', ' ', '03-11-2000', '06-04-2020', '01-01-0000', '12-31-9999',
        '01-01-2000', '01-31-2000', '03-31-2000', '05-31-2000',
        '07-31-2000', '08-31-2000', '10-31-2000', '12-31-2000',
        '04-30-2000', '06-30-2000', '09-30-2000', '11-30-2000',
        '02-01-2000', '02-28-2000', '02-29-2000', '02-30-2000',
        '01-00-2000', '01-32-2000', '04-31-2000', '06-31-2000',
        '09-31-2000', '11-31-2000', '00-01-2000', '13-01-2000',
        '-01-2000', '01--2000', '01-01-', '-01-01-2000', '01-01-2000-',
        '01-01', '01-2000', '2000-01-01', '01-01-200', '01-01-20000',
        '1-1-2000', '1-01-2000', '01-1-2000', '001-01-2000',
        '01-001-2000', '01-01-02000', '01/01/2000', '01.01.2000',
        '01 01 2000', '01--01--2000', 'ab-01-2000', '01-ab-2000',
        '01-01-abcd', '+01-01-2000', '01-+1-2000', '01-01-+2000',
        ' 01-01-2000', '01-01-2000 ', '01 -01-2000', '01- 01-2000',
        '01-01- 2000', ' 02 - 29 - 2000 ', '12-12-0001', '12-12-1000'
    ]
    for i in range(36):
        month = r.randrange(0, 14)
        day = r.randrange(0, 33)
        year = r.randrange(0, 10000)
        kind = r.randrange(6)
        if kind == 0:
            values.append(f'{month:02d}-{day:02d}-{year:04d}')
        elif kind == 1:
            values.append(f'{month}-{day}-{year}')
        elif kind == 2:
            values.append(f'{month:02d}-{day}-{year:04d}')
        elif kind == 3:
            values.append(f'{month}-{day:02d}-{year:04d}')
        elif kind == 4:
            sep = r.choice(['/','.',':','_',' '])
            values.append(f'{month:02d}{sep}{day:02d}{sep}{year:04d}')
        else:
            values.append(r.choice([
                f'{month:02d}-{day:02d}-{year:03d}',
                f'{month:03d}-{day:02d}-{year:04d}',
                f'{month:02d}-{day:03d}-{year:04d}',
                f'{month:02d}-{day:02d}-{year:05d}'
            ]))
    return [[value] for value in values]

strategy_description = 'Use a compact curated suite for exact format, month and day boundaries, February limits, empty and malformed strings, whitespace, signs, separators, and year-width variations, followed by deterministic randomized probes over nearby numeric boundaries and width deviations.'