# Intent: Value Vacation Finder

**Purpose.** Each week, find the best-value vacations for Graham and Anjali: combinations of
flights and lodging in places we already want to visit, priced against what that same trip
normally costs.

**How.** Travel connectors (Expedia, Tripadvisor, and SlickTrip, Booking.com, Brek and Viator
once connected) search a short list of target places for 2 date windows each, 2–9 months
ahead. A script adds up the total cost and compares it with that place's past prices.

**Output.** One private Artifact, "Vacation value list", refreshed every Sunday morning:
this week's top picks, a full ranked table with booking links, and an archive of past weeks.

**Where we want to go.** Mostly Western European and Southeast Asian cities (7–21 days).
Short trips (3–5 days) to Quebec City and other Quebec areas (driving, lodging only),
Newfoundland, Halifax and New York City. Later: African gorilla-trek and safari gateways,
and multi-day bike trips (Anjali's interest; parked for now as too complex).

**Success.** Within about 8 weeks every target has a price history. The list then reliably
flags trips at least 15% below their usual cost, and at least one of them is good enough
that we book it ourselves.

**Never.** It never books, pays or holds anything. It never calls a trip "undervalued"
without a price history behind it. A human reviews everything before any decision.
