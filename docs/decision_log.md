# Decision log

Changes that alter what the scan searches or how results are judged. Newest first.
Format: date / decision / reason / alternatives / implications / follow-up.

## Decision 001: monthly scan around Anjali's four trip types (2026-12-13)
- **Decision:** Organize `config/targets.yaml` by `trip_type`. Anjali's four types are
  scanned in full every month with 2 in-season date windows per place:
  - `family_atlantic`: Halifax, Prince Edward Island, Gros Morne, Cape Breton. 2 adults and
    their child (priced as age 3 with own seat; Graham confirmed), flying.
  - `southeast_asia_long`: Singapore, Kota Kinabalu and Kuching (Borneo), Hanoi, Da Nang,
    Ho Chi Minh City.
  - `active_ski`: cross-country skiing in Oslo, Lillehammer/Sjusjøen, Åre, Levi, Oberstdorf
    and Hinterzarten.
  - `all_inclusive`: Riviera Maya, Punta Cana, Montego Bay, Guanacaste, Aruba, St. Lucia.
    4 adults in 2 rooms (us + one set of parents).

  The earlier list keeps scanning (Graham's choice) but rotates 6 places a month, 1 window
  each. The scan runs on the Friday nearest the last day of each month instead of every
  Sunday. The budget is about 110 connector calls a run, Anjali's types first.
- **Reason:** Anjali sent the trips she most wants. Monthly is enough for trips months away,
  and it leaves room for more places per run.
- **Alternatives:** switch the earlier list off (rejected by Graham); price the
  all-inclusives per couple (rejected: 4 adults matches the real trip); drive to Atlantic
  Canada (rejected: Halifax is about 11 hours away and Gros Morne needs a ferry).
- **Implications:**
  - Peer comparisons are now within a trip type, not a region.
  - History is matched on place, nights and party. So a 4-adult total is never compared
    with a 2-adult one, and old Halifax rows (2 adults) don't count for the family trip.
  - Rental cars and trains from the airport are not priced (Gros Morne, Cape Breton, the
    ski towns).
  - With a run only once a month, a place needs about 3 months of runs before it can be
    labelled "undervalued".
- **Follow-up:** child's age confirmed as 3 (2026-12-13). Check after the first run that Tripadvisor prices
  cover both rooms for the all-inclusives.
