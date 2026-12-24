import random

def G(seed):
    r = random.Random(seed)
    cases = [
        "", "03-11-2000", "06-04-2020", "01-01-2007", "12-31-1999",
        "02-01-2000", "02-28-2021", "02-29-2020", "02-29-2021", "02-30-2020",
        "02-00-2020", "02-31-2020", "01-00-2020", "01-01-0000", "01-31-2005",
        "01-32-2011", "03-31-2005", "03-32-2011", "04-30-2040", "04-31-3000",
        "05-31-2005", "05-32-2005", "06-30-2005", "06-31-2005", "07-31-2005",
        "07-32-2005", "08-31-2005", "08-32-2005", "09-30-2005", "09-31-2005",
        "10-31-2005", "10-32-2005", "11-30-2005", "11-31-2005", "12-31-2005",
        "12-32-2005", "00-01-2000", "13-01-2000", "15-01-2012", "21-31-2000",
        "04122003", "20030412", "2003-04", "2003-04-12", "04-2003", "06/04/2020",
        "04-12-2003", "4-12-2003", "04-1-2003", "4-1-2003", "004-12-2003",
        "04-012-2003", "04-12-03", "04-12-0003", "04--2003", "-12-2003",
        "04-12-", "aa-12-2003", "04-bb-2003", "04-12-aaaa", " 04-12-2003",
        "04-12-2003 ", "04 -12-2003", "04- 12-2003", "04-12- 2003", "01-01-1",
        "01-01-10000", "02-29-9999", "02-30-9999", "12-01+2000", "01.01.2000",
        "01-01-2000-", "01-01-", "--", "1-1-1", "00-00-0000", "09-09-0001",
        "11-30-1", "11-30-0001", "  ", "\t", "02-29-1900", "02-29-2000",
        "02-29-2400", "02-29-2100", "06-04-2020\n"
    ]
    if r.random() < 0.85:
        return [cases[r.randrange(len(cases))]]
    month = r.randrange(0, 15)
    day = r.randrange(0, 35)
    year = r.randrange(0, 10001)
    style = r.randrange(8)
    if style == 0:
        value = "%02d-%02d-%04d" % (month, day, year)
    elif style == 1:
        value = "%d-%d-%d" % (month, day, year)
    elif style == 2:
        value = "%02d/%02d/%04d" % (month, day, year)
    elif style == 3:
        value = "%02d-%02d" % (month, day)
    elif style == 4:
        value = "%02d-%02d-%04d-x" % (month, day, year)
    elif style == 5:
        value = "%02d--%04d" % (month, year)
    elif style == 6:
        value = " %02d-%02d-%04d" % (month, day, year)
    else:
        value = "%02d-%02d-%04d " % (month, day, year)
    return [value]

strategy_description = "Deterministically sample a broad pool of date strings covering valid dates, every month-length boundary, February's 29-day rule, zero and out-of-range fields, malformed separators and component widths, whitespace, nonnumeric fields, missing or extra components, and unusual years; occasionally generate additional randomized variants."
