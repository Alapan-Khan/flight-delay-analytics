from pathlib import Path

import duckdb
import pytest

DB = Path("data/flights.duckdb")
pytestmark = pytest.mark.skipif(not DB.exists(), reason="database not built")

@pytest.fixture(scope="module")
def con():
    c = duckdb.connect(str(DB), read_only=True)
    yield c
    c.close()

def scalar(con, sql):
    return con.execute(sql).fetchone()[0]

def test_row_count_matches_loaded_months(con):
    assert scalar(con, "SELECT COUNT(*) FROM flights") == 7_043_858

def test_date_range(con):
    assert str(scalar(con, "SELECT MIN(FlightDate) FROM flights"))[:10] == "2025-08-01"
    assert str(scalar(con, "SELECT MAX(FlightDate) FROM flights"))[:10] == "2026-07-31"

def test_blank_delay_only_for_cancelled_or_diverted(con):
    assert scalar(con, """SELECT COUNT(*) FROM flights
        WHERE ArrDelay IS NULL AND Cancelled = 0 AND Diverted = 0""") <= 1

def test_arrdel15_matches_minutes(con):
    assert scalar(con, """SELECT COUNT(*) FROM flights
        WHERE ArrDelayMinutes IS NOT NULL
          AND (ArrDelayMinutes >= 15) <> (ArrDel15 = 1)""") == 0

def test_no_duplicate_flights(con):
    assert scalar(con, """SELECT COUNT(*) FROM (
        SELECT 1 FROM flights
        GROUP BY FlightDate, Reporting_Airline, Flight_Number_Reporting_Airline,
                 Origin, Dest, CRSDepTime
        HAVING COUNT(*) > 1)""") == 0