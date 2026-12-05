import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlretrieve
from zipfile import ZipFile, is_zipfile

BASE = ("https://transtats.bts.gov/PREZIP/"
        "On_Time_Reporting_Carrier_On_Time_Performance_1987_present_{y}_{m}.zip")
MONTHS = [(2025, m) for m in range(8, 13)] + [(2026, m) for m in range(1, 7)]

RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

def zip_ok(path):
    try:
        with ZipFile(path) as z:
            return z.testzip() is None
    except Exception:
        return False

for y, m in MONTHS:
    target = RAW / f"ontime_{y}_{m:02d}.zip"
    if target.exists() and zip_ok(target):
        print("have", target.name)
        continue
    tmp = target.with_suffix(".part")
    for attempt in range(1, 4):
        try:
            urlretrieve(BASE.format(y=y, m=m), tmp)
            if not is_zipfile(tmp):
                raise ValueError("not a valid ZIP")
            tmp.replace(target)
            print("downloaded", target.name, round(target.stat().st_size / 1e6, 1), "MB")
            break
        except (HTTPError, URLError, ConnectionError, OSError, ValueError) as e:
            print(f"attempt {attempt} failed for {y}-{m:02d}: {e}")
            tmp.unlink(missing_ok=True)
            time.sleep(5)
    else:
        print("GAVE UP on", y, m)