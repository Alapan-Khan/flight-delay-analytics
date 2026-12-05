# Metric definitions

## Scope
- **Source:** U.S. Bureau of Transportation Statistics, Airline On-Time Performance Data, Reporting Carrier table (1987-present)
- **Coverage:** non-stop U.S. domestic flights by certified carriers with at least 0.5% of domestic scheduled passenger revenue. This is not every U.S. flight.
- **Unit of analysis:** one scheduled flight on one date
- **Period:** 12 months, built up one month at a time

## Flight status
- **Scheduled flight:** every row in the data
- **Flown flight:** Cancelled = 0 and Diverted = 0. One flight in the 12-month data (YX 5859, JFK to MVY, 6 Sep 2025) meets this but has no     recorded arrival delay; it is excluded from on-time and delay metrics.
- **Cancelled flight:** Cancelled = 1 (no arrival delay recorded)
- **Diverted flight:** Diverted = 1 (no arrival delay recorded in this table)

## Metrics
| Metric | Numerator | Denominator |
|---|---|---|
| On-time rate | Flown flights with arrival delay under 15 minutes (ArrDel15 = 0) | Flown flights |
| Delay rate | Flown flights with arrival delay of 15 minutes or more (ArrDel15 = 1) | Flown flights |
| Cancellation rate | Cancelled flights | Scheduled flights |
| Diversion rate | Diverted flights | Scheduled flights |
| Average arrival delay | Sum of ArrDelayMinutes | Flown flights |

- **On-time threshold:** arrival 15 minutes or more after the scheduled time counts as delayed. This matches the source's ArrDel15 flag, which I verified equals (ArrDelayMinutes >= 15) for all flown flights in July 2026.
- **ArrDelayMinutes** is ArrDelay with early arrivals set to 0, so the average arrival delay does not offset late flights against early ones. It measures lateness only, not typical arrival versus schedule.
- **Cancelled and diverted flights** are excluded from the on-time and delay rates because the source records no arrival delay for them. They are reported separately, so on-time rate alone does not show the passenger experience. Read it together with the cancellation rate.
- **Cancellation causes** (CancellationCode): A = carrier, B = weather, C = National Air System, D = security. Causes are as reported by carriers.

## Rankings
- Carrier rankings include only carriers with at least **10,000 scheduled flights** in the period. Airport rankings include only airports with at least **10,000 flown arrivals**. This keeps small samples from topping or bottoming a list by chance. The cut-off is a judgment call, not a statistical rule. The monthly carrier table uses a lower floor of 1,000 flights per carrier-month.
- Every ranking shows flight counts beside the rate.
- **Arrival performance is attributed to the destination airport.** An airport's on-time rate is the share of flights arriving there that were on time. It is not a measure of departures.
- **Carriers are reporting carriers**, the airline that operates the flight. Regional carriers (Envoy, SkyWest, Republic, PSA) fly for mainline brands such as American, United, Delta and Alaska, so a brand's service is not the same as its reporting-carrier row.

## Coverage
- 12 carriers have records for the full period (2025-08-01 to 2026-07-31).
- Two carriers have partial coverage and are flagged `partial`, never ranked against full-period carriers: Hawaiian Airlines (records end 2025-12-31) and Spirit Airlines (records end 2026-05-01). The data does not state why records stop.

## Data checks (July 2026)
- 631,970 scheduled flights: 612,038 flown, 16,530 cancelled, 3,402 diverted
- No duplicate flights on date, carrier, flight number, origin, destination and scheduled departure time
- Cancellation rate 2.62%, diversion rate 0.54%, on-time rate 71.66%, average arrival delay 23.49 minutes (flown flights)
- These are one-month check values, not findings

## Limitations
- Descriptive analysis only. Patterns here do not show why delays happen.
- Airline comparisons can reflect differences in airports, routes and times of day, not just the airline itself.