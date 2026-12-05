from pathlib import Path

import duckdb

OUT = Path("reports/tables")
OUT.mkdir(parents=True, exist_ok=True)
con = duckdb.connect("data/flights.duckdb", read_only=True)

queries = {
    # Carrier summary comes from the saved SQL file (includes coverage flag)
    "carrier_summary": Path("sql/01_carrier_summary.sql").read_text(),

    "monthly_overall": """
        SELECT date_trunc('month', FlightDate) AS month,
               COUNT(*) AS scheduled,
               COUNT(ArrDel15) AS flown,
               SUM(CASE WHEN ArrDel15 = 0 THEN 1 END) AS on_time_flights,
               SUM(Cancelled) AS cancelled,
               ROUND(100.0 * SUM(Cancelled) / COUNT(*), 2) AS cancel_rate_pct,
               ROUND(100.0 * SUM(CASE WHEN ArrDel15 = 0 THEN 1 END) / COUNT(ArrDel15), 2) AS on_time_rate_pct
        FROM flights
        GROUP BY 1
        ORDER BY 1""",

    "monthly_carrier": """
        SELECT c.name AS airline,
               f.Reporting_Airline AS carrier,
               date_trunc('month', f.FlightDate) AS month,
               COUNT(*) AS scheduled,
               COUNT(f.ArrDel15) AS flown,
               SUM(CASE WHEN f.ArrDel15 = 0 THEN 1 END) AS on_time_flights,
               SUM(f.Cancelled) AS cancelled,
               ROUND(100.0 * SUM(CASE WHEN f.ArrDel15 = 0 THEN 1 END) / COUNT(f.ArrDel15), 2) AS on_time_rate_pct,
               ROUND(100.0 * SUM(f.Cancelled) / COUNT(*), 2) AS cancel_rate_pct
        FROM flights f
        LEFT JOIN read_csv('reference/carriers.csv') c ON f.Reporting_Airline = c.code
        GROUP BY 1, 2, 3
        HAVING COUNT(*) >= 1000
        ORDER BY 3, 1""",

    "airport_arrivals": """
        SELECT Dest AS airport,
               DestState AS state,
               COUNT(ArrDel15) AS flown_arrivals,
               SUM(CASE WHEN ArrDel15 = 0 THEN 1 END) AS on_time_flights,
               ROUND(100.0 * SUM(CASE WHEN ArrDel15 = 0 THEN 1 END) / COUNT(ArrDel15), 2) AS on_time_rate_pct
        FROM flights
        GROUP BY Dest, DestState
        HAVING COUNT(ArrDel15) >= 10000
        ORDER BY on_time_rate_pct""",
}

for name, q in queries.items():
    q = q.strip().rstrip(";")
    path = (OUT / f"{name}.csv").as_posix()
    con.execute(f"COPY ({q}) TO '{path}' (HEADER, DELIMITER ',')")
    print("wrote", path)