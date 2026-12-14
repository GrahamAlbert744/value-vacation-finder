# Connector inventory (checked 2026-12-09)

Checked with `session_connectors_status` (what this account has) and `search_mcp_registry`
(what exists). Search again every few months, because new travel connectors keep appearing.

## Connected and used by the monthly scan
| Connector | Tools | What we use it for | What it teaches |
|---|---|---|---|
| **Expedia** | `search_flights`, `search_hotels` | Round-trip BOS fares (sort by price, `filter_basic_economy`, `number_of_stops`), plus a deals check for lodging (`discounted_only`) | Structured search with filters; reading prices, history and forecasts. Each fare lists `fare_name` and `baggage_fees` (carry-on allowed or not, FIRST_BAG fee in USD), checked 2026-12-13; `filter_basic_economy` misses Air Canada "BASIC" fares |
| **Tripadvisor** | `search_hotels`, `compare_hotels`, `hotel_details` | Value-sorted lodging (`sortBy: BEST_VALUE`, `minReviewScore: 4`), review subratings | Pairing a price source with a quality source |
| **Google Calendar** | `list_events`, `suggest_time` | Optional: skip date windows that clash with known commitments | Using personal context in a routine |
| **scheduled-tasks** | `create_scheduled_task`, `run_scheduled_task` | Runs `prompts/monthly_scan.md`: fires every Friday, scans only on the Friday nearest the month's end | Routines |
| **claude-artifacts** | `publish_version`, `get_artifact` | Republishes the "Vacation value list" page | Living, shareable outputs |

## To connect (Graham: claude.ai → Settings → Connectors → Browse, then switch on in the session)
| Connector | Why | Role once connected |
|---|---|---|
| **SlickTrip** | Flight and hotel search with **price-drop alerts** and bucket lists. The closest thing to a Skyscanner-style deal tracker | Second flight quote, and alerts for the best candidates |
| **Booking.com** | Large accommodation inventory, including apartments | Lodging cross-check |
| **Brek** | Wholesale / private hotel rates | Lodging cross-check, which may undercut retail prices |
| **Viator** | Tours and experiences, including gorilla permits and treks, and safaris | Activities cost; needed for the Africa tier |

Also in the registry, not planned: GetYourGuide and Civitatis (Viator alternatives), and
Tineo (itinerary manager with Airbnb search).

## Searched for, does not exist
- **Skyscanner**, **Kayak** and **Google Flights**: no connector in the registry. Expedia
  flights covers this role, with SlickTrip added later.
- Airbnb / Vrbo: no direct connector. Expedia `search_hotels` with `property_types: [VR]`
  covers vacation rentals.

## Never use for this project
LetsFG, AUTONOMAD and Otto Travel can **book and take payment**. This project is decision
support only.
