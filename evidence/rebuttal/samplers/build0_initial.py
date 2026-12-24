import random

def generate(seed):
    r = random.Random(seed)
    cases = [
        "03-11-2000", "06-04-2020", "01-01-2007", "12-31-1999",
        "02-29-2000", "02-29-2021", "02-30-2020", "02-00-2020",
        "01-00-2020", "01-01-0000", "04-30-2040", "04-31-3000",
        "06-30-2005", "06-31-2005", "09-30-2005", "09-31-2005",
        "11-30-2005", "11-31-2005", "01-31-2005", "03-31-2005",
        "05-31-2005", "07-31-2005", "08-31-2005", "10-31-2005",
        "12-31-2005", "01-32-2011", "00-01-2000", "13-01-2000",
        "15-01-2012", "21-31-2000", "04-0-2040", "",
        "04122003", "20030412", "2003-04", "2003-04-12", "04-2003",
        "06/04/2020", "04-12-2003", "4-12-2003", "04-1-2003",
        "4-1-2003", "004-12-2003", "04-012-2003", "04-12-03",
        "04-12-0003", "04--2003", "-12-2003", "04-12-",
        "aa-12-2003", "04-bb-2003", "04-12-aaaa", " 04-12-2003",
        "04-12-2003 ", "04 -12-2003", "04- 12-2003", "04-12- 2003",
        "01-01-1", "01-01-10000", "02-29-9999", "02-30-9999",
        "12-01+2000", "01.01.2000", "01-01-2000-",
    ]
    if r.random() < 0.7:
        value = cases[r.randrange(len(cases))]
    else:
        month = r.randrange(0, 15)
        day = r.randrange(0, 35)
        year = r.randrange(0, 10001)
        style = r.randrange(5)
        if style == 0:
            value = "%02d-%02d-%04d" % (month, day, year)
        elif style == 1:
            value = "%d-%d-%d" % (month, day, year)
        elif style == 2:
            value = "%02d/%02d/%04d" % (month, day, year)
        elif style == 3:
            value = "%02d-%02d" % (month, day)
        else:
            value = "%02d-%02d-%04d-x" % (month, day, year)
    return [value]

strategy_description = "Generate deterministic string probes covering valid dates, month and day boundaries, February, malformed separators and widths, nonnumeric fields, whitespace, and unusual years."
