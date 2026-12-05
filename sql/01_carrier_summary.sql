SELECT c.name AS airline,
       f.Reporting_Airline AS carrier,
       MIN(f.FlightDate) AS first_day,
       MAX(f.FlightDate) AS last_day,
       CASE WHEN MIN(f.FlightDate) = DATE '2025-08-01'
             AND MAX(f.FlightDate) = DATE '2026-07-31'
            THEN 'full' ELSE 'partial' END AS coverage,
       COUNT(*) AS scheduled,
       ROUND(100.0 * SUM(CASE WHEN f.ArrDel15 = 0 THEN 1 END) / COUNT(f.ArrDel15), 2) AS on_time_rate_pct,
       ROUND(100.0 * SUM(f.Cancelled) / COUNT(*), 2) AS cancel_rate_pct
FROM flights f
LEFT JOIN read_csv('reference/carriers.csv') c ON f.Reporting_Airline = c.code
GROUP BY c.name, f.Reporting_Airline
HAVING COUNT(*) >= 10000
ORDER BY coverage, on_time_rate_pct DESC;