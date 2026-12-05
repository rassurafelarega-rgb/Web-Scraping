# Antigravity Task: E-CAR INTEL repository organization and six-source / three-method scraping audit

You are working inside the existing repository:
https://github.com/rassurafelarega-rgb/Web-Scraping

The project is an Ethiopian used-car comparison and recommendation portal for a Debre Berhan University Data Science capstone. The goal of this task is to ORGANIZE, AUDIT, TEST, and report the existing project—not to fake a successful scrape.

## Non-negotiable requirements

1. Preserve the existing Flask portal and its working routes/templates/services. Do not replace the project with a new unrelated app.
2. Work on a dedicated local branch named `antigravity/scraping-audit`. Do not push directly to main. Do not delete the three existing method branches.
3. Evaluate all SIX sources against all THREE methods (18 combinations):
   - AfroMekina: https://afromekina.com/cars
   - Adey Market: https://adey-market.com/categories/cars
   - Jiji Ethiopia: https://jiji.com.et/cars
   - EthioDrive: https://ethiodrive.com/
   - CarGebeya: https://www.cargebeya.com/buy-cars
   - Ethiocar: https://ethiocar.net/
4. Methods:
   - Static HTML: ordinary HTTP retrieval and HTML parsing.
   - Dynamic browser: Selenium or Playwright, only when JavaScript rendering/interactions are actually required.
   - API: officially documented or explicitly authorized API only.
5. Do not assume every site supports every method. A method can be marked `not_applicable`, `not_verified`, `blocked_by_policy`, `no_public_api_found`, or `technical_failure`. These are valid outcomes.
6. Do not bypass CAPTCHA, authentication, access denials, paywalls, bot checks, IP blocks, robots directives or rate limits. Stop and log the result.
7. Do not collect seller names, phone numbers, emails, usernames, account IDs or other personal contact data.
8. Do not fabricate listing rows, URLs, timestamps, API results, selector evidence, or success reports. Search snippets and manually viewed cards are not scraped data.
9. Do not bulk collect unless terms, robots rules and required permissions have been checked and the source config explicitly authorizes collection. If policy is unclear, do a metadata-only connectivity/policy probe and leave collection disabled.
10. The user must be able to explain the code. Keep implementation readable, modular, documented, and covered by tests.

## First: inspect before changing

- Inspect the entire repository tree, git status, current branch, commit history and all three method branches.
- Read README, source configs, source audit, prior test reports, requirements, scraper modules, pipeline, database schema, app routes/services and existing tests.
- Identify duplicated, misplaced, missing, stale, nonfunctional or conflicting files.
- Record current behavior before refactoring. Run the existing tests and portal smoke test.
- Do not overwrite a working app, database schema or documented user decisions without a clear reason.

## Organize the repository

Use this target logical layout, adapting carefully to preserve working code:

```text
app/                         Flask portal
configs/sources/             one JSON config per six marketplaces
configs/source_method_matrix.json
data/raw/<source>/<method>/  immutable raw responses and extraction output
data/processed/              normalized and quality-checked records
data/external/               authorized supplemental reference data
database/                    schema and parameterized queries
documentation/                source, method, cleaning, data and run reports
notebooks/                    EDA, feature engineering and evaluation
prompts/                      Antigravity prompts
reports/                      final report artifacts
scraper/static/               static HTML method
scraper/dynamic/              Selenium/Playwright method
scraper/api/                  documented API method
scripts/                      preflight, run, validate and report commands
tests/                        unit and integration tests
```

If the current project uses a flat scraper module structure, migrate it only if imports/tests can be safely updated. Avoid needless folder churn. Keep each source adapter separate from each collection engine: method engine handles transport/browser/API; source adapter handles selectors, field mapping and pagination.

## Source/method test procedure

For each of the 18 combinations, produce a structured test record with:
- source_id and source_name
- method
- listing_url
- test_started_at_utc
- DNS resolution result
- HTTP status and redirect chain (where applicable)
- content type and response byte count
- robots.txt retrieval and relevant directives
- terms/policy URL and review status
- permission status
- whether page content is server-rendered or requires JavaScript (only when directly observed)
- whether an official documented/authorized API exists
- selectors or documented API schema, only when actually inspected
- number of genuine records extracted (must be 0 if no extraction happened)
- errors and exact exception class/message
- decision: success / partial / not_verified / technical_failure / blocked_by_policy / no_public_api_found / not_applicable
- next action

### Static HTML tests
- Use a normal GET request with a descriptive user agent, timeout, and conservative request rate.
- Check HTTP status, redirects, content type, response size, HTML parseability and whether vehicle card text is in the response HTML.
- Do not guess CSS selectors. Inspect actual downloaded HTML and document selectors with a small sample.
- Only extract a very small sample when permission and site rules allow it.
- Save response evidence and raw extraction separately. Keep source URL and UTC collection timestamp.
- Never parse personal contact data.

### Dynamic browser tests
- First compare the ordinary HTML response with rendered DOM.
- Use Selenium/Playwright only if listing data genuinely appears after JavaScript or interaction.
- Use explicit waits; do not use stealth plugins, CAPTCHA solvers, proxy rotation, fingerprint spoofing or other evasion.
- If a challenge, login wall, denial or rate limit appears, stop and record it.
- Do not run a browser against all pages indiscriminately. A single authorized test page is enough to establish feasibility.

### API tests
- Search the site's own documentation/help/developer pages for an official API.
- Only call an endpoint if official docs or written authorization establish its use.
- Record API documentation URL, endpoint, HTTP method, query parameters, pagination, response schema, rate limits and license/permission.
- Do not inspect or reverse-engineer private undocumented endpoints or copy browser-internal XHR calls as an API.
- If none exists, record `no_public_api_found`. Do not substitute NHTSA or a generic vehicle VIN API as a marketplace listing API. Any external vehicle specification dataset must be kept separately and labeled supplemental.

## Data model and output organization

Canonical vehicle record fields:
- source_id, source_name, source_listing_id
- source_url, collected_at_utc, collection_method
- make, model, year, asking_price_etb, mileage_km
- fuel_type, transmission, condition, location
- raw_title, raw_price_text, raw_specs_json, quality_flags

Keep raw values and normalized values separate. Preserve conflicting source values and flag them; do not silently choose a value. Deduplicate using source_id + source_listing_id or canonical URL, not just make/model/year. Do not merge listings from different sources unless match logic is explainable and auditable.

Store output under:
`data/raw/<source_id>/<method>/`
Use JSONL for raw records and CSV for normalized extracts. Never overwrite raw evidence. Do not commit large data files, credentials or personal information.

## Validation and tests

Add tests for:
- all six source configs load and have unique source IDs
- all 18 combinations appear in the method matrix
- collection is disabled unless all required policy gates are true
- canonical schema and provenance fields
- malformed/missing price, year and mileage handling
- duplicate detection
- no personal contact fields in outputs
- stop conditions for 401/403/429, CAPTCHA and robots/terms denial
- retries limited to transient network and server errors
- no API endpoint is called unless documented/authorized
- portal tests still pass

Run:
- unit tests
- lint/type checks if already configured
- source config validation
- a no-collection preflight across six sources
- a Flask portal smoke test

Do not treat a failed network request as a website block unless the HTTP response explicitly proves it. DNS failure in the user's environment is a network-resolution problem. Record environment, date and exception.

## Required deliverables

1. A cleaned, coherent repository structure while preserving the existing portal.
2. `documentation/repository_audit.md` — before/after structure, findings and files changed.
3. `documentation/scraping_test_results.md` — readable 6 × 3 matrix with evidence and accurate statuses.
4. `data/reports/source_method_results.json` — machine-readable 18-combination report.
5. `documentation/source_permissions.md` — terms, robots, permission and restrictions for all six sources.
6. `documentation/runbook_windows.md` — exact Windows PowerShell commands for setup, preflight, authorized sample run, validation and app startup.
7. `tests/` coverage for safety gates and schema.
8. Updated README with real current counts and known blockers.
9. A list of any work the user must do (for example, obtain written permission or run the probe from a network where DNS works).

## Final report format

Provide:
- exact branch and commit
- concise repository tree
- tests run and pass/fail
- 6 × 3 table: method status, records extracted, blocker/evidence, permission status
- exact paths of raw outputs and logs
- any actual errors (not guesses)
- explicit statement of verified record count
- whether the Flask portal still works
- remaining tasks and user actions

Never claim the scraper works unless you show actual records produced by the collector, each with a source URL, collection timestamp, and raw evidence. A method can be technically successful but still not authorized for collection; report those as separate dimensions.
