# Intent: Value Vacation Finder

**Purpose.** Each week, find the best-value vacations for Graham and Anjali: combinations of
flights and lodging in places we already want to visit, priced against what that same trip
normally costs.

**How.** Travel connectors (Expedia, Tripadvisor, and SlickTrip, Booking.com, Brek and Viator
once connected) search a short list of target places for 2 date windows each, 2–9 months
ahead. A script adds up the total cost and compares it with that place's past prices.

**Output.** One private Artifact, "Vacation value list", refreshed once a month (the Friday
nearest the month's end): the best trips of each trip type, a full ranked table with booking
links, and an archive of past runs.

**Where we want to go.** Anjali's list (2026-12-13), scanned in full every month:
- **With our child, near-term:** Halifax, Prince Edward Island, Gros Morne National Park
  (Newfoundland) and Cape Breton Island. Flights for 2 adults and the child, summer dates.
- **Long trips:** Southeast Asia: Borneo (Kota Kinabalu, Kuching), Singapore and Vietnam.
- **Active:** cross-country skiing in Scandinavia (and Finnish Lapland) and Germany.
- **Warm and easy:** all-inclusives anywhere in the Caribbean or Central America, for us and
  one set of parents (4 adults, 2 rooms).

The earlier list still rotates a few places a month: Western European cities, other Southeast
Asian cities, and short trips (Quebec by car, St. John's, New York City). Later: African
gorilla-trek and safari gateways, and multi-day bike trips (Anjali's interest; parked for
now as too complex).

**Success.** Within about 3 monthly runs every place on Anjali's list has a price history. The list then reliably
flags trips at least 15% below their usual cost, and at least one of them is good enough
that we book it ourselves.

**Never.** It never books, pays or holds anything. It never calls a trip "undervalued"
without a price history behind it. A human reviews everything before any decision.
