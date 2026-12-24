import random

def G(seed):
    r = random.Random(seed)
    cases = [
        "03-11-2000",
        "15-01-2012",
        "04-0-2040",
        "06-04-2020",
        "01-01-2007",
        "03-32-2011",
        "",
        "04-31-3000",
        "06-06-2005",
        "21-31-2000",
        "04-12-2003",
        "04122003",
        "20030412",
        "2003-04",
        "2003-04-12",
        "04-2003",
        "00-01-1900",
        "01-00-1900",
        "01-32-1900",
        "02-29-0000",
        "02-30-0999",
        "04-30-2020",
        "04-31-2020",
        "12-31-9999",
        "12-19-0000",
        "01-01-1900 ",
        " 01-01-1900",
        "01-01-1900\n",
        "01/01/1900",
        "01-01-190",
        "01-01-19000",
        "1-01-1900",
        "01-1-1900",
        "01-01-19a0",
        "01--1900",
        "01-01-",
        "-01-1900",
        "01-01-0000",
        "02-01-2024",
        "11-30-2024"
    ]
    index = seed % len(cases)
    if index < len(cases):
        return [cases[index]]
    month = r.randrange(0, 15)
    day = r.randrange(0, 35)
    year = r.randrange(0, 10000)
    form = seed % 8
    if form == 0:
        return [str(month).zfill(2) + "-" + str(day).zfill(2) + "-" + str(year).zfill(4)]
    if form == 1:
        return [str(month) + "-" + str(day) + "-" + str(year).zfill(4)]
    if form == 2:
        return [str(month).zfill(2) + "/" + str(day).zfill(2) + "/" + str(year).zfill(4)]
    if form == 3:
        return [str(month).zfill(2) + "-" + str(day).zfill(2) + "-" + str(year)]
    if form == 4:
        return [str(month).zfill(2) + "-" + str(day).zfill(2)]
    if form == 5:
        return [str(month).zfill(2) + "-" + str(day).zfill(2) + "-" + str(year).zfill(4) + "-extra"]
    if form == 6:
        return [" " + str(month).zfill(2) + "-" + str(day).zfill(2) + "-" + str(year).zfill(4)]
    return [str(month).zfill(2) + "-" + str(day).zfill(2) + "-" + str(year).zfill(4) + " "]
