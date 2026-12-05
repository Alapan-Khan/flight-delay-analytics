from pathlib import Path
from zipfile import ZipFile

import duckdb
import pandas as pd

COLS = ["FlightDate", "Reporting_Airline", "Flight_Number_Reporting_Airline",
        "Origin", "OriginState", "Dest", "DestState", "CRSDepTime", "Distance",
        "ArrDelay", "ArrDelayMinutes", "ArrDel15", "Cancelled",
        "CancellationCode", "Diverted"]

con = duckdb.connect("data/flights.duckdb")
con.execute("DROP TABLE IF EXISTS flights")
first = True

for zp in sorted(Path("data/raw").glob("*.zip")):
    with ZipFile(zp) as z:
        name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
        with z.open(name) as f:
            df = pd.read_csv(f, usecols=COLS, low_memory=False)
    df = df[COLS]
    df["FlightDate"] = pd.to_datetime(df["FlightDate"])
    if first:
        con.execute("CREATE TABLE flights AS SELECT * FROM df")
        first = False
    else:
        con.execute("INSERT INTO flights SELECT * FROM df")
    print(zp.name, len(df))

print(con.execute("SELECT COUNT(*) FROM flights").fetchone())