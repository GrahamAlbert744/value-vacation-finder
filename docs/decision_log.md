# Decision log

Changes that alter what the scan searches or how results are judged. Newest first.
Format: date / decision / reason / alternatives / implications / follow-up.

## Decision 003: basic fares plus bag fee for the all-inclusives too (2026-12-13)
- **Decision:** Turn `basic_fare_with_bag_fee` on for `all_inclusive`, with
  `checked_bags: 4` (one checked bag per adult, charged each way). The rest of the
  Decision 002 rule is unchanged, including the 6-hour layover limit.
- **Reason:** In the first monthly run, Cancún (both windows), Punta Cana (both) and
  Montego Bay (May) had no valid flight. The cheap fares from Boston were United, American
  and Delta basic economy or Air Canada / Aeromexico BASIC. Graham asked for the same rule.
- **Alternatives:** keep excluding basic fares (those places stay unpriced, or are priced
  only through a JetBlue retry that often has very long layovers).
- **Implications:** all-inclusive flight prices can now include bag fees; rows priced
  before this (JetBlue retries) are left as they are, since a non-basic fare passed.
- **Follow-up:** none.

## Decision 002: basic fares plus bag fee for Atlantic Canada (2026-12-13)
- **Decision:** For `family_atlantic` only, accept a basic fare with no carry-on when the
  connector lists its checked-bag fee. The flight price then adds 2 checked bags × the
  FIRST_BAG fee × 2 (each way). Rows carry `fare_basic` and `bag_fee_usd`, and a basic fare
  without a bag fee is never priced.
- **Reason:** In the first monthly run, Halifax, PEI and Cape Breton found no valid flight.
  Air Canada sells only BASIC fares on those routes, and Expedia's basic-economy filter
  misses them. Graham chose to price them with the bag fee rather than leave them out.
- **Alternatives:**
  - Keep excluding basic fares (rejected: Anjali's child trips would stay unpriced).
  - Accept basic fares without adding bags (rejected: understates the real cost).
- **Implications:**
  - "Each way" and 2 bags are assumptions: the connector gives the fee per bag but not per
    direction, so the higher reading is used, and a basic fare never looks cheaper than it is.
  - A seat-choice fee (also extra on basic fares) is not added.
  - The other trip types still exclude basic fares.
- **Follow-up:** done the same day for `all_inclusive` (Decision 003).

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
