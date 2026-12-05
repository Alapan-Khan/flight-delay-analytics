# U.S. Flight Delay and Cancellation Analysis

An end-to-end analysis of 12 months of U.S. domestic flight performance (Aug 2025 to Jul 2026, 7.04 million scheduled flights): a repeatable download and load pipeline, SQL metrics in DuckDB, automated data-quality and metric tests, and a three-page Power BI dashboard.

**Start here:** [`FINDINGS.md`](FINDINGS.md) (short findings memo) and [`METRICS.md`](METRICS.md) (metric definitions and limitations).

## Headline results
- 77.6% of flown flights arrived on time; 1.8% of scheduled flights were cancelled.
- Carrier on-time rates among full-period carriers range from 81.5% (Delta) to 72.3% (JetBlue).
- Monthly on-time rate fell from 83.4% (Sep 2025) to 71.7% (Jul 2026).

## Dashboard
`flight_delay_dashboard.pbix` (open in Power BI Desktop). Three pages: Overview, Carriers, Airports.

**Overview**

![Overview page](docs/dashboard_1_overview.jpg)

**Carriers** (12 full-period carriers charted; Hawaiian and Spirit are marked partial in the table)

![Carriers page](docs/dashboard_2_carriers.jpg)

**Airports** (lowest arrival on-time rate first)

![Airports page](docs/dashboard_3_airports.jpg)

## Data
U.S. Bureau of Transportation Statistics, Airline On-Time Performance Data, Reporting Carrier table: https://www.transtats.bts.gov. The raw monthly files are not stored in this repository. BTS does not state a data licence on the download pages; check their terms before reusing the data.

## How to rerun
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
python src/download.py          # downloads 12 monthly ZIPs to data/raw (~470 MB, resumes and validates)
python src/load_duckdb.py       # builds data/flights.duckdb
python src/export_tables.py     # writes summary tables to reports/tables/
pytest                          # data-quality and metric-logic tests
```
Run from the project root. To change the period, edit `MONTHS` in `src/download.py` and the date range in `tests/test_data_quality.py`.

## Project layout
| Path | Purpose |
|---|---|
| `src/` | download, load into DuckDB, export summary tables |
| `sql/` | metric queries |
| `reference/carriers.csv` | carrier code to name and role (mainline or regional) |
| `reports/tables/` | exported summary tables used by the dashboard |
| `tests/` | data-quality and metric-logic tests |
| `notebooks/` | exploration and SQL walkthrough |

## Key design decisions
- On-time rate = flights under 15 minutes late / flown flights. Cancellation rate = cancelled / scheduled flights. Rates are always computed from counts, never by averaging percentages.
- Arrival performance is attributed to the destination airport.
- Rankings need at least 10,000 flights (carriers) or flown arrivals (airports). Carriers with partial coverage are flagged and excluded from rankings.

## Limitations
- Descriptive only: the analysis does not explain why delays happen.
- Airline and airport differences reflect route mix, hubs, weather and time of day, not just performance.
- Hawaiian (ends Dec 2025) and Spirit (ends May 2026) have partial records; the data does not say why.
- One flight (Republic 5859, JFK to MVY, 6 Sep 2025) is flown but has no recorded arrival delay and is excluded from on-time metrics.
- The 10,000-flight cut-off is a judgment call.
- Regional carriers fly for mainline brands, so reporting-carrier results are not brand-level service.
- BTS covers carriers with at least 0.5% of domestic scheduled passenger revenue, not every U.S. flight.
