# Source audit and permission register

**Status: INCOMPLETE. No Ethiopian listing source is approved for automated collection.** This register distinguishes page visibility from permission to collect.

## 1. Cars45 Ethiopia — static HTML candidate

- Candidate URL: https://www.cars45et.com/listing
- Investigation date: 2026-12-05
- Evidence: publicly indexed listing page output exposed ETB asking prices, makes, model/year, condition, transmission, mileage and listing summaries.
- Static HTML accessibility: search/indexed page content visible; direct HTML fetch and DOM inspection not completed.
- robots.txt: https://www.cars45et.com/robots.txt — could not be retrieved in the available research/browser environment.
- Terms: current applicable terms could not be verified.
- Collection permission: NOT CONFIRMED.
- Difficulty: page content easy to inspect from indexed output; actual selector inspection and runtime collection remain untested.
- Decision: PENDING. Do not collect until terms, robots and teacher/source approval are documented.

## 2. ethioCars — dynamic JavaScript candidate

- Candidate URL: https://ethiocars.com/cars
- Investigation date: 2026-12-05
- Evidence: page search/filter controls and popular makes/regions were visible; the accessible page extraction displayed "Failed to load listings."
- Dynamic implementation: client-side loading is plausible but not confirmed. Inspect in a normal browser before deciding Selenium is necessary.
- robots.txt: https://ethiocars.com/robots.txt — could not be retrieved in the available research/browser environment.
- Terms: current applicable terms could not be verified.
- Collection permission: NOT CONFIRMED.
- Difficulty: listing cards were not available in the accessible page view; Selenium, selectors and any underlying public endpoint were not tested.
- Decision: PENDING. Do not collect until terms, robots and teacher/source approval are documented.

## 3. NHTSA vPIC — public API reference source

- Endpoint: https://vpic.nhtsa.dot.gov/api/vehicles/GetMakesForVehicleType/car?format=json
- Documentation: https://vpic.nhtsa.dot.gov/api/
- Investigation date: 2026-12-05
- Evidence: API returned JSON successfully with 195 passenger-car makes. Six make rows for Toyota, Hyundai, BYD, Suzuki, Nissan and Kia were saved as a reference sample in the API branch.
- Registration: API FAQ states that registration is not required.
- Rate behavior: API documentation states automated traffic rate control is used. Collector spaces requests and should stop on errors/throttling.
- Coverage limitation: NHTSA vPIC is a US manufacturer-reported vehicle catalog, not Ethiopian market listing data. Do not use it as Ethiopian prices/listings.
- Decision: approved for limited public reference-data use subject to sensible request pacing and attribution; not a substitute for an Ethiopian external dataset.

## Execution environment finding

Direct outbound HTTPS from the isolated execution container failed DNS resolution for the candidate sites and the API host. This is an environment/network limitation, not evidence that a source site blocked or rejected the scraper. The research browser could view indexed listing pages and the vPIC makes response. No CAPTCHA or anti-bot challenge was encountered in the inspected evidence.

## Audit template for future sources

- Source name and canonical URL:
- Date/time checked and reviewer:
- Terms URL and relevant section:
- robots.txt URL and relevant directives:
- Privacy/data-protection concerns:
- Static HTML accessible? Evidence:
- JS-rendered interface suitable for Selenium? Evidence:
- Pagination / request behavior:
- API or documented export? Evidence:
- Rate limits, attribution and licensing:
- Permission required? Contact and response:
- Teacher approval and date:
- Decision: approved / rejected / permission required / pending:
- Allowed scope, request rate and retention rules:
- Evidence files/links:

## Stop conditions

Stop and log access denied, CAPTCHA, authentication requirements, rate limits or other anti-automation controls. Do not rotate identities, evade restrictions or scrape personal contact details. Seek permission or use an approved alternative. Do not label a static page as dynamic or substitute geocoding for the external dataset merge.
