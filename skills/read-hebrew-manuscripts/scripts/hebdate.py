"""hebdate.py <year> <month> <day>: civil date and weekday of a Hebrew date, e.g. hebdate.py 5708 Iyar 5
A Hebrew day begins at sunset on the evening before. Dates are Gregorian."""
import sys
from datetime import date
def _elapsed(y):
    m = (235*y-234)//19; p = 12084+13753*m; q = 29*m+p//25920
    return q+(3*(q+1)%7 < 3)
def new_year(y):
    a, b, c = _elapsed(y-1), _elapsed(y), _elapsed(y+1)
    return b+(2 if c-b == 356 else 1 if b-a == 382 else 0)
_OFFSET = date(2023, 9, 16).toordinal()-new_year(5784)  # 1 Tishri 5784
def months(y):
    n = new_year(y+1)-new_year(y); leap = n > 380
    m = [("Tishri", 30), ("Heshvan", 30 if n % 10 == 5 else 29), ("Kislev", 29 if n % 10 == 3 else 30), ("Tevet", 29), ("Shevat", 30)]
    m += [("Adar1", 30), ("Adar2", 29)] if leap else [("Adar", 29)]
    return m+[("Nisan", 30), ("Iyar", 29), ("Sivan", 30), ("Tammuz", 29), ("Av", 30), ("Elul", 29)]
def civil(y, month, day):
    n = new_year(y)+_OFFSET
    for name, size in months(y):
        if name.lower() == month.lower():
            if not 1 <= day <= size: raise ValueError(f"{name} {y} has {size} days")
            return date.fromordinal(n+day-1)
        n += size
    raise ValueError(f"No month {month} in {y}. Months: "+", ".join(q for q, _ in months(y)))
if __name__ == "__main__":
    if len(sys.argv) != 4: sys.exit(__doc__)
    try: r = civil(int(sys.argv[1]), sys.argv[2], int(sys.argv[3]))
    except ValueError as e: sys.exit(str(e))
    print(r.isoformat(), r.strftime("%A"))
