import random

def G(seed):
    r = random.Random(seed)
    out = []
    fixed = [
        '03-11-2000', '15-01-2012', '04-0-2040', '06-04-2020',
        '01-01-2007', '03-32-2011', '', '04-31-3000', '06-06-2005',
        '21-31-2000', '04-12-2003', '04122003', '20030412', '2003-04',
        '2003-04-12', '04-2003', '01-01-0000', '12-31-9999',
        '02-29-2000', '02-30-2000', '02-28-2000', '04-30-2000',
        '04-31-2000', '06-30-2000', '06-31-2000', '09-30-2000',
        '11-30-2000', '11-31-2000', '01-00-2000', '01-32-2000',
        '00-01-2000', '13-01-2000', '1-1-2000', '1-01-2000',
        '01-1-2000', '01-01-200', '01-01-20000', '001-01-2000',
        '01-001-2000', '01-01-02000', ' 01-01-2000', '01-01-2000 ',
        '01 -01-2000', '01- 01-2000', '01-01- 2000', '01/01/2000',
        '01.01.2000', '01--2000', '--', '---', '12-12-', '-12-2000',
        '12-12-20a0', 'ab-12-2000', '+01-01-2000', '01-+1-2000',
        '01-01-+2000', '01--1-2000', '  ', '0', 'null'
    ]
    out.extend(fixed)
    for i in range(150):
        kind = r.randrange(10)
        if kind < 4:
            month = r.randrange(1, 13)
            day = r.randrange(1, 32)
            year = r.randrange(0, 10000)
            out.append(f'{month:02d}-{day:02d}-{year:04d}')
        elif kind == 4:
            month = r.choice([0, 13, -1, 14, 99])
            day = r.randrange(-2, 35)
            year = r.randrange(0, 10000)
            out.append(f'{month}-{day}-{year:04d}')
        elif kind == 5:
            month = r.randrange(1, 13)
            day = r.choice([0, 32, 33, -1, 99])
            year = r.randrange(0, 10000)
            out.append(f'{month:02d}-{day}-{year:04d}')
        elif kind == 6:
            month = r.randrange(1, 13)
            day = r.randrange(1, 32)
            year = r.randrange(0, 10000)
            parts = [str(month), str(day), str(year)]
            out.append(r.choice([
                '-'.join(parts),
                '-'.join(parts) + '-',
                '-' + '-'.join(parts),
                '-'.join(parts[:2]),
                '-'.join(parts[1:])
            ]))
        elif kind == 7:
            month = r.randrange(1, 13)
            day = r.randrange(1, 32)
            year = r.randrange(0, 10000)
            sep = r.choice(['/','.',':','_',' ','--'])
            out.append(f'{month:02d}{sep}{day:02d}{sep}{year:04d}')
        elif kind == 8:
            month = r.randrange(1, 13)
            day = r.randrange(1, 32)
            year = r.randrange(0, 10000)
            base = f'{month:02d}-{day:02d}-{year:04d}'
            out.append(r.choice([base.upper(), 'x' + base, base + 'x', base.replace('-', '')]))
        else:
            month = r.randrange(1, 13)
            day = r.randrange(1, 32)
            year = r.randrange(0, 10000)
            out.append(r.choice([
                f'{month:02d}-{day:02d}-{year:03d}',
                f'{month:03d}-{day:02d}-{year:04d}',
                f'{month:02d}-{day:03d}-{year:04d}',
                f'{month:02d}-{day:02d}-{year:05d}'
            ]))
    return [[x] for x in out]

strategy_description = 'Use curated specification boundaries and malformed-format cases, then deterministic random probes covering valid dates, invalid month/day ranges, width deviations, separators, whitespace, signs, and nonnumeric content.'