# Weekly vacation value scan (routine prompt)

Run this every Sunday morning from the value-vacation-finder folder. The scheduled task
runs this file. Decision support only: **never book, hold, pay or sign in to anything.**

## 1. Set up the run
- Run date = today (local date). Run ID = `vvf_<YYYYMMDD>`.
- Read `config/targets.yaml` and `config/traveler_profile.yaml`.
- Pick the places for this run, using only `active: true` entries:
  - **8 primary** and **2 short**, choosing the ones scanned least recently (compare the
    `place` and `run_date` columns in `data/history.csv`; a place never scanned goes first).
    Mix the regions roughly evenly.
- For each place, build **2 date windows** inside the next 2–9 months: one about 2–4 months
  out and one about 5–9 months out. Each window uses one of the place's `nights` values.
  Departures go on a Friday or Saturday. Avoid US holiday peaks unless that is the only
  option. Use dates that are valid in the future.
- Optional: if Google Calendar is connected, skip windows that clash with all-day busy events.

## 2. Search (about 60 calls at most; stop early if you hit limits)
For each place × window:
1. **Flights** (skip when `needs_airfare: false`): Expedia `search_flights`, origin `BOS`,
   destination the first airport code, 2 adults, economy, `filter_basic_economy: true`,
   `number_of_stops: 1`, `sort_type: PRICE`, `limit: 5`, `filter_nearby_airport: true`.
   Pick the cheapest itinerary that is reasonable: no layover longer than 6 hours, total
   time not more than about 1.5× the fastest, and not a fare named "Basic Economy". The
   filter misses some (seen 2026-12-09). Record `price.total_price` (the **total for 2
   adults**) and a one-line summary (airline, via, durations, fare name). Expedia returns
   no per-itinerary booking link, so leave `flight_link` empty and never construct one.
   If SlickTrip is connected, also get its quote and keep the lower one, saying which
   source you used.
2. **Lodging**: Tripadvisor `search_hotels`, location = place, checkIn/checkOut = window,
   `guests: 2`, `sortBy: BEST_VALUE`, `filters.minReviewScore: 4`, `pricingMode: QUICK`,
   `limit: 5`. **Check-in = the flight's arrival date** (overnight flights land a day
   later), and check-out = the return departure date. `nights` = the hotel nights.
   Pick the **cheapest total among the results rated 4.0 or better**. Total = `displayPrice`
   + `displayTaxesAndFees`. If a much better-rated one costs less than 15% more, mention it in
   `notes`. Link = `https://www.tripadvisor.com` + `hotelReviewUrl` with the query string
   removed. If Tripadvisor has no prices, use Expedia `search_hotels` with
   `guest_rating: VERY_GOOD`, `sort_type: CHEAPEST`, `discounted_only: true`. Record the
   **total stay price** (nightly price × nights if only a nightly price is given; say so in
   `notes`), the name, the rating, the source and the link. If Booking.com or Brek is connected, check the same property
   or a cheaper one rated 4.0 or better, and keep the lowest price.
3. **Activities**: only if Viator is connected and the place is in the `later` tier.
   Otherwise leave it empty.

If a connector fails or returns nothing, keep the row with `"status": "connector_failed"`
and say which connector in `notes`. **Never estimate or invent a price.**

## 3. Save raw rows (as you go)
Connector results are large: a flight search returns about 10–15k tokens. **Append each
row to the file as soon as that place × window is done**, so nothing is lost if the
conversation gets compacted. Don't wait for the end.
The file is `data/runs/<YYYY-MM-DD>_raw.json`: a JSON list with one object per place × window:
```json
{"run_id": "vvf_20261213", "run_date": "2026-12-13", "place": "Lisbon, Portugal",
 "tier": "primary", "region": "Western Europe", "needs_airfare": true,
 "depart_date": "2027-03-12", "return_date": "2027-03-19", "nights": 7, "status": "ok",
 "flight_usd": 1240.0, "flight_summary": "TAP, nonstop, 6h55 out / 8h10 back",
 "flight_link": "https://...", "lodging_name": "...", "lodging_rating": 4.5,
 "lodging_total_usd": 980.0, "lodging_source": "Tripadvisor", "lodging_link": "https://...",
 "activities_usd": null, "notes": ""}
```

## 4. Score and build the page
```powershell
python scripts/2026-12-09_score_weekly_scan.py data/runs/<YYYY-MM-DD>_raw.json
```
This writes `data/runs/<date>.csv`, updates `data/history.csv` and renders
`data/site/index.html`.

## 5. Publish
- Read the slug and the last version from `references/artifact.md`.
- Republish `data/site/index.html` as `index.html` with `publish_files` (slug +
  base_version; the artifact is private, so no `shared_live`). If the publish reports a
  conflict, call `get_artifact` and retry once with the live version.
- Update `references/artifact.md` with the new version and date.

## 6. Report
In 3–5 lines: how many trips were priced, the top 3 (place, dates, total, value label),
any connector failures, and the Artifact link. Don't commit `data/`, because it is git-ignored.
