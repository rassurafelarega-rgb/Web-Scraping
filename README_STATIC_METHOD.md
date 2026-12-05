# Static HTML method branch — six-source evaluation

This branch is the isolated implementation and testing track for **static HTML collection**. It must evaluate all six registered E-CAR INTEL sources, not just one assigned marketplace.

## Six sources in scope

| Source ID | Marketplace | Listing URL | Current evidence |
|---|---|---|---|
| afromekina | AfroMekina | https://afromekina.com/cars | Indexed cards expose vehicle fields; direct HTML not downloaded |
| adey_market | Adey Market | https://adey-market.com/categories/cars | Indexed listing text visible; direct HTML not downloaded; aggregator rights need review |
| jiji_ethiopia | Jiji Ethiopia | https://jiji.com.et/cars | Browser-readable category page; terms require consent for user-content copying |
| ethiodrive | EthioDrive | https://ethiodrive.com/ | Structured cards reported in reconnaissance; direct HTML not downloaded |
| cargebeya | CarGebeya | https://www.cargebeya.com/buy-cars | Homepage filters/cards visible; listing route needs direct validation |
| ethiocar | Ethiocar | https://ethiocar.net/ | Detailed vehicle cards visible in browser research; raw HTML not downloaded |

## Method definition

Use ordinary HTTP GET and parse the downloaded HTML. Confirm the fields actually exist in the response before writing selectors. Do not use Selenium in this branch to compensate for a page that has not been inspected; if data is client-rendered, record that finding and evaluate it in the dynamic branch.

## Current verified result (2026-12-05)

- Direct HTTP tests from the assistant execution environment failed DNS resolution for all six domains.
- This is an environment limitation, not proof of website blocking.
- No raw listing HTML was downloaded by the collector.
- No CSS selectors were verified against downloaded HTML.
- No scraper-collected Ethiopian listing records exist yet.
- robots/terms/permission are not cleared for bulk collection.

## Rules

- Read each source config in `configs/sources/` and the central `configs/source_method_matrix.json`.
- Collection stays disabled unless policy/permission checks have been completed and recorded.
- Do not copy Jiji user content without required consent. Adey Market is an aggregator; review the rights for underlying listings.
- Stop on CAPTCHA, login, HTTP 401/403/429, robots prohibition, explicit denial or terms restriction.
- Never collect seller names, phone numbers, email addresses or account identifiers.
- Keep raw response evidence and extracted records separately under `data/raw/<source_id>/static_html/`.
- Keep source URL and UTC timestamp on every record.
- Do not fabricate rows or treat search snippets as scrape output.

## Required branch deliverables

1. Static preflight results for all six sources.
2. Actual HTML samples only where access and permission allow.
3. Per-source selectors and field mapping backed by inspected HTML.
4. A machine-readable result for all six source/method combinations.
5. Tests for parsing, missing fields, duplicate handling and policy stop conditions.
6. A report stating exact record counts and blockers.

**Status:** static method evaluation pending direct network access, HTML inspection and policy clearance.
