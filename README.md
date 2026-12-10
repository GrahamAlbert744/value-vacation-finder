# Value Vacation Finder

## Purpose card
- **Question:** Which flight + lodging combinations, in places we already want to visit,
  cost well below what that same trip usually costs?
- **Why I care:** travel for Graham and Anjali on a budget, and the same "value" lens I
  use for stocks and houses.
- **Hypotheses (draft):**
  - For the same place and quality, shoulder-season dates cut the total trip cost by 20%
    or more.
  - Total trip cost ranks places differently than flight price alone.
  - Booking 4–6 months ahead beats 2 months ahead on total cost for Europe and Southeast Asia.
- **Data:** Expedia (flights, hotels) and Tripadvisor (value-sorted hotels, reviews), both
  connected. SlickTrip, Booking.com, Brek and Viator are to connect. Google Calendar for
  open dates.
- **Artifact + audience:** "Vacation value list", a private Artifact refreshed every
  Sunday, for Graham and Anjali.
- **Status:** active (2026-12-09). Rebuilt as a weekly connector routine. The old manual
  pipeline is in `archive/`.
- **Tools this teaches:** travel connectors with filters; adding registry connectors; a
  scheduled task (routine); republishing one stable Artifact.
- Method: [../standards/research-lifecycle.md](../standards/research-lifecycle.md)

## What it does
Every Sunday morning a scheduled routine searches about 10 target places
(`config/targets.yaml`) for 2 date windows each, 2–9 months ahead. It prices flights from
BOS plus good-value lodging (Quebec trips are lodging only). Each total is compared with
that place's price history, and the routine publishes a ranked list with booking links for
human review. It never books anything.

See `intent.md` for the purpose and `CLAUDE.md` for how it runs.
