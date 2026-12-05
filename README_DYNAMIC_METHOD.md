# Dynamic browser method branch — six-source evaluation

This branch is the isolated implementation and testing track for **JavaScript-rendered/browser-interaction collection**. It must evaluate all six registered E-CAR INTEL sources, not just Adey Market.

## Six sources in scope

| Source ID | Marketplace | Listing URL | Current evidence |
|---|---|---|---|
| afromekina | AfroMekina | https://afromekina.com/cars | Indexed listing cards; dynamic rendering not established |
| adey_market | Adey Market | https://adey-market.com/categories/cars | Indexed listing text; dynamic rendering not established; aggregator rights need review |
| jiji_ethiopia | Jiji Ethiopia | https://jiji.com.et/cars | Category page readable; dynamic rendering not established; terms require consent for copying user content |
| ethiodrive | EthioDrive | https://ethiodrive.com/ | Structured cards reported; dynamic rendering not established |
| cargebeya | CarGebeya | https://www.cargebeya.com/buy-cars | Search filters visible; dynamic rendering not established |
| ethiocar | Ethiocar | https://ethiocar.net/ | Detailed cards visible; dynamic rendering not established |

## Method definition

First compare the ordinary HTTP response with the browser-rendered DOM. Use Selenium or Playwright only when vehicle listings or pagination genuinely require JavaScript or interaction. Do not assume a site is dynamic because it has filters or animations.

## Current verified result (2026-12-05)

- No Selenium/Playwright collector run was executed in the assistant environment.
- Browser research rendering is not equivalent to a locally executed Selenium/Playwright scrape.
- No browser DOM selectors or interaction flows were verified.
- No scraper-collected Ethiopian listing records exist yet.
- robots/terms/permission are not cleared for bulk collection.

## Rules

- Read each source config in `configs/sources/` and `configs/source_method_matrix.json`.
- Use explicit waits, a visible normal browser and a conservative test.
- Do not use stealth, proxy rotation, fingerprint spoofing, CAPTCHA solvers or login/access bypass.
- Stop on CAPTCHA, login, HTTP 401/403/429, robots prohibition, explicit denial or terms restriction.
- Never collect seller names, phone numbers, email addresses or account identifiers.
- Adey Market aggregates third-party content; resolve both platform and underlying content rights before collection.
- Do not copy Jiji user content without required consent.
- Save output under `data/raw/<source_id>/dynamic_browser/`, with source URL and UTC timestamp.
- Do not fabricate rows or describe browser search results as scraped data.

## Required branch deliverables

1. Static-vs-rendered DOM comparison for all six sources.
2. Evidence showing which sources actually require browser rendering.
3. Interaction and pagination description where permitted.
4. Machine-readable results for all six source/method combinations.
5. Tests for waits, timeouts, policy stop conditions and record provenance.
6. Exact counts and blockers in the final report.

**Status:** dynamic method evaluation pending local browser execution and policy clearance.
