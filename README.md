\# Value Vacation Finder

## Purpose card
- **Question:** Can I find trips from Boston whose total cost (flights, lodging,
  activities) is well below comparable trips, without giving up safety or quality?
- **Why I care:** family travel on a budget, and the same "value" lens I use for stocks
  and houses.
- **Hypotheses (draft):**
  - For the same destination and quality, shoulder-season dates cut the total trip cost
    by 20% or more.
  - Total trip cost ranks destinations differently than flight price alone.
- **Data:** the Expedia and Tripadvisor connectors, Viator (not connected yet), travel
  advisories, and Google Calendar for open dates.
- **Artifact + audience:** a trip page with a cost breakdown against benchmarks, for my
  family.
- **Status:** parked (2026-12-06).
- **Tools this teaches:** saving structured connector data with run IDs; a scheduled
  price watch.
- Method: [../standards/research-lifecycle.md](../standards/research-lifecycle.md)



Value Vacation Finder is a Python data science project that identifies potentially undervalued vacation opportunities from Boston.



The project is inspired by value-investing and value-property screening workflows. Instead of screening stocks or real estate, it screens possible vacations by comparing the actual estimated cost of a trip against comparable benchmark trips.



\## Core Question



Can we find safe, attractive, high-quality vacations where the combined cost of flights, lodging, and activities is meaningfully below comparable alternatives?



\## Initial Scope



\- Origin city: Boston

\- Preferred airport: BOS

\- Travelers: 2 adults

\- Trip length: 7 to 21 days

\- Update frequency: manual only

\- MVP mode: destination watchlist search



\## Primary Sources



\- Skyscanner: flights

\- Expedia: hotels and flight/hotel comparison data

\- Tripadvisor: hotels, reviews, and lodging quality

\- Viator: tours, attractions, and experiences

\- Travel Advisory: safety and risk screening



\## Core Outputs



\- Ranked vacation candidates

\- Total estimated trip cost

\- Estimated fair value

\- Estimated discount percentage

\- Travel advisory flags

\- Final recommendation tier



\## Project Status



Phase 6: draft scoring and scoring-readiness tooling complete. Benchmarking,

Canadian travel advisory integration, passport/visa rules, and final

scoring/ranking are not yet built — see `docs/project_status.md` and

`references/project_full_instructions.md` for the full picture.

