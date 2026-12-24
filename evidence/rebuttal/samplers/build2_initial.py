import random

def G(seed):
    r = random.Random(seed)
    kind = seed % 20
    years = ["0000", "0001", "0999", "1900", "2000", "2004", "2020", "9999"]
    year = years[r.randrange(len(years))]
    valid_months = [1, 3, 5, 7, 8, 10, 12]
    thirty_months = [4, 6, 9, 11]
    if kind == 0:
        month = r.choice(valid_months)
        day = r.randrange(1, 32)
        return [str(month).zfill(2) + "-" + str(day).zfill(2) + "-" + year]
    if kind == 1:
        month = r.randrange(1, 13)
        return [str(month).zfill(2) + "-00-" + year]
    if kind == 2:
        month = r.choice(valid_months)
        return [str(month).zfill(2) + "-32-" + year]
    if kind == 3:
        month = r.choice(thirty_months)
        return [str(month).zfill(2) + "-31-" + year]
    if kind == 4:
        return ["00-01-" + year]
    if kind == 5:
        return ["13-01-" + year]
    if kind == 6:
        return ["02-29-" + year]
    if kind == 7:
        return ["02-30-" + year]
    if kind == 8:
        return ["1-1-" + year]
    if kind == 9:
        return ["01-1-" + year]
    if kind == 10:
        return ["01-01-" + year[1:]]
    if kind == 11:
        return ["01-01-" + year + "0"]
    if kind == 12:
        return ["01/01/" + year]
    if kind == 13:
        return ["01-01"]
    if kind == 14:
        return ["01-01-" + year + "-extra"]
    if kind == 15:
        return ["0101" + year]
    if kind == 16:
        return [" 01-01-" + year]
    if kind == 17:
        return ["01-01-" + year + " "]
    if kind == 18:
        return [""]
    month = r.randrange(1, 13)
    if month in thirty_months:
        day = r.randrange(1, 31)
    elif month == 2:
        day = r.randrange(1, 30)
    else:
        day = r.randrange(1, 32)
    return [str(month).zfill(2) + "-" + str(day).zfill(2) + "-" + year]
