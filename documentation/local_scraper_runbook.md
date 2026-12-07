# E-CAR INTEL local scraper runbook

## Scope
Runs 18 checks: six selected Ethiopian marketplaces x static HTML, rendered browser DOM and documented API.

- Static: Requests + BeautifulSoup.
- Dynamic: Playwright Chromium.
- API: only an endpoint explicitly configured as documented and authorized.
- Timestamped JSON and CSV audit reports are saved to reports/scraping_runs/.
- Diagnostic mode counts likely vehicle-card links in memory only; it does not save listing records.
- Listing JSON is persisted only when the source config explicitly enables collection and the robots check permits it.

## Windows PowerShell setup

    cd "C:\Users\ceosu\Web-Scraping"
    py -3.11 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
    python -m playwright install chromium
    python run_scraping.py

If PowerShell blocks activation, run:
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

## Run modes

Diagnostic only (recommended first):
    python run_scraping.py

Collection mode (only after permission checks and config updates):
    python run_scraping.py --collect

For each source, collection requires terms_reviewed=true, platform_permission_confirmed=true, collection_enabled=true, robots permission and any required content-owner consent. Never change these values based on assumption. Jiji requires particular care because its terms restrict reuse of user content and harvesting personal information.

## Output
- reports/scraping_runs/scraping_audit_<UTC timestamp>.json
- reports/scraping_runs/scraping_audit_<UTC timestamp>.csv
- Approved records: data/raw/<source_id>/<method>/listings_<UTC timestamp>.json

Candidate count is not a verified record count. The generic parser is a starting point; source-specific selectors and field mapping need inspection and validation. The parser intentionally does not infer make/model and redacts apparent phone/email patterns from stored listing text.

## Limitations and troubleshooting
1. Website markup changes; generic heuristics may return zero or noisy candidates.
2. API status remains no_documented_authorized_api_configured until a legitimate API is documented and configured. No private endpoint is guessed.
3. DNS, ISP, geographic restrictions, or website availability may differ on your PC.
4. The collector stops on CAPTCHA/challenge pages and HTTP 401, 403 or 429. It does not bypass access controls.
5. Missing make/model/fuel/transmission/condition values require reviewed source-specific mapping; no values are fabricated.
6. requests and Playwright must be tested on your Windows network.

- DNS error: try the URL in your normal browser and run nslookup domain.com.
- playwright_not_installed: run python -m playwright install chromium.
- robots_not_confirmed_allowed: do not collect; inspect the current robots policy and permissions.
- page_loaded_no_candidates: inspect the page DOM and add reviewed selectors only after permission is confirmed.
- HTTP 403/429 or challenge: stop; do not evade.
