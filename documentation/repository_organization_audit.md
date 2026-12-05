# Repository organization audit and implementation map

**Date:** 2026-12-05  
**Repository:** https://github.com/rassurafelarega-rgb/Web-Scraping  
**Default branch:** main

## 1. Existing repository inspection

The repository currently contains:
- Flask app: routes, service modules, templates, CSS and JavaScript.
- MySQL schema and query starter files.
- Six source configuration files under `configs/sources/`.
- Scraper stubs: `scraper/static_scraper.py`, `scraper/dynamic_scraper.py`, `scraper/api_collector.py`, shared utilities and a pipeline entry point.
- Raw, processed and external data folders currently containing placeholders only.
- Documentation, notebook README, report template and tests.
- Three method branches: `scraping/static-method`, `scraping/dynamic-method`, `scraping/api-method`.

The scraper modules are explicit TODO stubs. Their existence does not mean that a working collector has been implemented. The Flask portal and scraper must be audited separately.

## 2. Organization changes committed

### Main branch
- Rewrote README as the project-level entry point and documented all six sources, all three methods, the data flow, canonical provenance fields, safety gates, teacher rubric and Windows setup.
- Added `configs/source_method_matrix.json` containing all 18 source/method combinations with collection disabled by default.
- Added `prompts/antigravity_scraping_audit.md` with a complete local repository audit and controlled test procedure.
- Added `documentation/six_source_three_method_test_2026-12-05.md` and alternative-source investigation report in earlier commits.

### Method branches
Updated each method README so that each branch evaluates all six sources:
- `scraping/static-method`: static HTML feasibility across six sources.
- `scraping/dynamic-method`: browser-rendered DOM feasibility across six sources.
- `scraping/api-method`: official/documented API availability across six sources.

The branches remain separate method tracks. Do not permanently assign one source to one method; all 18 combinations are evaluated.

## 3. Target organization

The logical target structure is:

```text
app/                         Flask portal
configs/sources/             six source definitions
configs/source_method_matrix.json
data/raw/<source>/<method>/  immutable response evidence and raw extracts
data/processed/              normalized and quality-checked listings
data/external/               approved supplementary data
database/                    schema and queries
documentation/                audit, methodology and reports
notebooks/                    EDA and feature engineering
prompts/                      Antigravity instructions
reports/                      final report outputs
scraper/static/               static HTML engine/adapters
scraper/dynamic/              browser engine/adapters
scraper/api/                  documented API engine/adapters
scripts/                      probes, validation and pipeline commands
tests/                        unit and integration tests
```

The current main branch still has a flat scraper module layout. Moving those modules into subpackages is a local code change best performed by Antigravity with import/test validation. Do not move files solely for cosmetic reasons.

## 4. Canonical collection model

Every genuine listing record must preserve:
- source_id, source_name, source_listing_id
- source_url, collected_at_utc, collection_method
- make, model, year, asking_price_etb, mileage_km
- fuel_type, transmission, condition, location
- raw_title, raw_price_text, raw_specs_json, quality_flags

Raw evidence is immutable. Normalization and cleaning happen downstream. Never replace missing data with guesses. Never treat a search result or hand-entered example as a scraped row.

## 5. Method evaluation model

All six sources × all three methods = 18 test combinations.

- Static: retrieve and inspect ordinary HTML; verify listing data is in downloaded HTML before selectors are written.
- Dynamic: compare ordinary HTML to rendered DOM; use Selenium/Playwright only when JavaScript rendering or interaction is actually necessary.
- API: use only officially documented or explicitly authorized endpoints. `no_public_api_found` is a valid result.

Technical reachability, method feasibility and permission are separate statuses. A source can be technically reachable while collection remains unauthorized.

## 6. Known current limitations

- The assistant execution environment previously failed DNS resolution for all six direct HTTP requests.
- No raw listing HTML was downloaded by the collector.
- No Selenium/Playwright test was executed.
- No official marketplace listing API was verified.
- Verified scraper-collected Ethiopian listing records: 0.
- Permission is unverified for most sources; Jiji terms have explicit user-content consent restrictions; Adey Market requires third-party content rights review.
- The portal, database, cleaning and analytics still require local execution and test validation.

## 7. Next action

Open the repository locally in Antigravity and run the prompt at `prompts/antigravity_scraping_audit.md`. Ask it to inspect the actual repository, preserve the Flask portal, run tests, verify imports, and create the 18-combination evidence report. It must not claim success without raw outputs containing source URLs, UTC timestamps and actual response evidence.
