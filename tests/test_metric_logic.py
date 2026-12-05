import duckdb

def test_rates_use_the_documented_denominators():
    con = duckdb.connect()
    con.execute("""
        CREATE TABLE flights AS SELECT * FROM (VALUES
            (0.0, 0.0, 0.0),   -- on time
            (1.0, 0.0, 0.0),   -- late
            (NULL, 1.0, 0.0),  -- cancelled
            (NULL, 0.0, 1.0)   -- diverted
        ) t(ArrDel15, Cancelled, Diverted)""")
    on_time, cancel = con.execute("""
        SELECT 100.0 * SUM(CASE WHEN ArrDel15 = 0 THEN 1 END) / COUNT(ArrDel15),
               100.0 * SUM(Cancelled) / COUNT(*)
        FROM flights""").fetchone()
    assert on_time == 50.0   # 1 on-time of 2 flown flights
    assert cancel == 25.0    # 1 cancelled of 4 scheduled flights