# E-CAR INTEL

**E-CAR INTEL** is an Ethiopian vehicle comparison and recommendation portal built for the Data Science Web Technologies and Web Scraping capstone at Debre Berhan University.

The project evaluates six Ethiopian vehicle-listing sources with three collection approaches: static HTML, dynamic browser automation, and documented/authorized APIs. It preserves source provenance and reports honestly when a source/method combination is unavailable.

## Current project status

- Repository foundation, Flask portal, source registry, three method branches, and documentation are present.
- Six candidate sources are registered.
- The three collection modules on `main` are currently implementation stubs; they are not completed scrapers.
- **Verified scraper-collected Ethiopian listing records: 0.**
- Direct HTTP attempts from the assistant execution environment failed DNS resolution. This is not evidence of a target-site block.
- No dynamic-browser run or public listing API call has yet been demonstrated.
- Collection remains disabled in every source config until permission/terms and technical access are checked.
- The project is ready for a local Antigravity code audit and controlled source/method tests, not yet a completed data collection run.

## Six candidate sources

| ID | Source | Listing page | Current policy/technical status |
|---|---|---|---|
| `afromekina` | AfroMekina | https://afromekina.com/cars | Indexed listing fields visible; direct HTML and collection permission unverified |
| `adey_market` | Adey Market | https://adey-market.com/categories/cars | Indexed listings visible; aggregator/third-party content rights require review |
| `jiji_ethiopia` | Jiji Ethiopia | https://jiji.com.et/cars | Page structure visible; terms clauses 7.16–7.17 require consent for copying user content and harvesting user information |
| `ethiodrive` | EthioDrive | https://ethiodrive.com/ | Structured listing fields observed in prior reconnaissance; terms and direct access unverified |
| `cargebeya` | CarGebeya | https://www.cargebeya.com/buy-cars | Homepage filters/cards visible; terms and detail-page access unverified |
| `ethiocar` | Ethiocar | https://ethiocar.net/ | Detailed vehicle cards visible; terms and direct access unverified |

See:
- [Source audit](documentation/source_audit.md)
- [Six-source / three-method test report](documentation/six_source_three_method_test_2026-12-05.md)
- [Alternative source investigation](documentation/alternative_sources_investigation_2026-12-05.md)

## Required evaluation matrix: 6 sources × 3 methods

Every source must be evaluated against every method. Do not assign one website permanently to one method.

| Method | What to test | What counts as success |
|---|---|---|
| Static HTML | Ordinary HTTP GET, inspect returned HTML, parse visible listing cards and pagination | Real listing records extracted from downloaded HTML, with valid source URLs and timestamps |
| Dynamic browser | Selenium/Playwright only where page content genuinely requires JavaScript or user interaction | Browser-rendered listing records extracted without bypassing access controls |
| API | Find and use an officially documented or explicitly authorized API | Valid listing records returned by documented endpoint, with endpoint, parameters, pagination and license recorded |

An API result of `no_public_api_found` is a valid finding. Do not invent or reverse-engineer private endpoints. An API belonging to a different dataset (for example, vehicle specifications) is supplementary and must not be represented as an API for Ethiopian marketplace listings.

## Repository structure

```text
Web-Scraping/
├── app/                         # Flask portal and presentation layer
│   ├── routes.py
│   ├── services/                 # vehicle retrieval and recommendation logic
│   ├── templates/
│   └── static/
├── configs/
│   ├── sources/                  # one source-of-truth config per marketplace
│   └── source_method_matrix.json # all 18 source/method test combinations
├── data/
│   ├── raw/
│   │   └── <source_id>/<method>/ # immutable raw outputs; do not commit private data
│   ├── processed/                # cleaned and deduplicated records
│   └── external/                 # authorized supplemental datasets
├── database/                     # schema, indexes and parameterized queries
├── documentation/                # audits, data dictionary, methods and reports
├── notebooks/                    # EDA, feature engineering and evaluation
├── prompts/                      # Antigravity audit and implementation prompts
├── reports/                      # final report and executive summary
├── scraper/
│   ├── static/                   # static HTML adapters
│   ├── dynamic/                  # browser adapters
│   ├── api/                      # documented API adapters
│   ├── contracts.py              # canonical raw record contract
│   └── scraper_utils.py          # safe request, logging and retry utilities
├── scripts/                      # local probes, validation and orchestration
├── tests/                        # unit, integration and data-quality tests
├── .env.example
├── requirements.txt
└── run.py
```

The existing starter code may not yet match every folder shown above. The Antigravity audit prompt instructs the agent to reconcile the actual tree carefully, preserve working portal code, and avoid destructive bulk rewrites.

## Data flow

1. **Source registry:** load the six source configurations and policy gates.
2. **Preflight:** check DNS/HTTP reachability, redirects, robots.txt, terms URL and permission status. Record each check.
3. **Method discovery:** inspect whether the source is static, dynamic, or exposes a documented/authorized API. Test all three independently where appropriate.
4. **Raw collection:** save original response evidence and extracted fields separately by source and method.
5. **Normalization:** map source-specific fields into the canonical schema without discarding original text.
6. **Quality checks:** validate prices, years, mileage, required fields, duplicates and source links; flag conflicts rather than silently guessing.
7. **Database:** load only validated, permitted records using parameterized queries and stable source keys.
8. **Analytics:** compare makes/models/prices, engineer defensible features, and build recommendations.
9. **Portal:** expose search, comparison and explainable recommendations with links back to original listings.

## Canonical listing fields

Minimum fields:
- `source_id`, `source_name`, `source_listing_id`
- `source_url`, `collected_at_utc`
- `make`, `model`, `year`, `asking_price_etb`
- `mileage_km`, `fuel_type`, `transmission`, `condition`, `location`
- `raw_title`, `raw_price_text`, `raw_specs_json`
- `collection_method`, `quality_flags`

Optional fields such as body type, seats, horsepower, engine size and seller type may be retained when actually present. Do not collect seller phone numbers, email addresses, names, account identifiers or other personal contact data.

## Collection and safety rules

- A public page is not automatically permission to bulk collect or republish its content.
- Respect site terms, robots directives, rate limits and access restrictions. When policy is unclear, hold collection and request permission.
- Do not bypass CAPTCHA, login, paywalls, IP blocks, bot challenges or rate limits.
- Stop on HTTP 401/403/429, CAPTCHA, explicit denial or a robots/terms prohibition; record the event accurately.
- Retry only transient network/server failures with bounded exponential backoff.
- Never fabricate records, source URLs, timestamps, API responses or scrape-success claims.
- Search snippets and manually viewed cards are reconnaissance evidence, not collector output.
- Keep raw evidence immutable; never overwrite raw data during cleaning.
- Store secrets in `.env`; never commit credentials or personal data.

## Three method branches

The method branches are separate implementation/test tracks. Each branch must evaluate all six source configurations; they are not source-specific branches.

- [`scraping/static-method`](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/static-method)
- [`scraping/dynamic-method`](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/dynamic-method)
- [`scraping/api-method`](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/api-method)

Keep each method's code, logs and results isolated. Integrate only tested work into `main`.

## Teacher rubric — 30 marks

| Area | Marks | Evidence expected |
|---|---:|---|
| Static, dynamic and API scraping | 8 | Three methods evaluated, source/method evidence, responsible pagination/retries/logging |
| Cleaning and feature engineering | 6 | Audited transformations and at least two validated derived features |
| Database and retrieval | 5 | MySQL/MongoDB schema, keys, parameterized queries and aggregations |
| External merge and Data Science | 6 | Defensible merge, match-rate validation, database-backed analysis and 3+ visualizations |
| Best practices and reporting | 5 | Reproducibility, source audit, notebook, executive report, contribution and AI-use logs |

A target of 300–500 genuine records is a planning target, not a current result. Final count must reflect actual authorized records.

## Setup (Windows PowerShell)

```powershell
git clone https://github.com/rassurafelarega-rgb/Web-Scraping.git
cd Web-Scraping
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Run the portal with:

```powershell
python run.py
```

Run tests with:

```powershell
pytest -q
```

Use [the Antigravity audit prompt](prompts/antigravity_scraping_audit.md) to inspect and test the repository locally before implementing source adapters.

## Academic integrity and AI disclosure

AI may assist with planning, debugging, syntax, refactoring and code review. Team members must understand, test, document and be able to explain every submitted component. Follow the instructor's rules, record AI assistance in [the AI acknowledgment](documentation/ai_acknowledgment.md), and do not submit fabricated data or unsupported claims.


## Local scraping audit runner (6 sources × 3 methods)

The repository now includes a runnable diagnostic runner:

- `python run_scraping.py` tests static HTML and rendered DOM for AfroMekina, Adey Market, Jiji Ethiopia, EthioDrive, CarGebeya and Ethiocar, plus checks documented API configuration.
- It writes JSON and CSV reports under `reports/scraping_runs/`.
- Install browser support with `python -m playwright install chromium`.
- Start with diagnostic mode. It does not save listing records.
- Use `python run_scraping.py --collect` only after current terms, robots policy and required permissions are reviewed and explicitly enabled in the source configuration.

See [Windows local scraper runbook](documentation/local_scraper_runbook.md). The generic parser is a baseline requiring source-specific selector validation; a detected candidate is not a verified dataset record. No undocumented/private API endpoints are guessed, and access denials/challenges are not bypassed.
