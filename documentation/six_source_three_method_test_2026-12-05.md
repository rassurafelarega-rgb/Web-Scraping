# Six-source, three-method scraping feasibility test

**Date:** 2026-12-05  
**Project:** E-CAR INTEL  
**Scope:** AfroMekina, Adey Market, Jiji Ethiopia, EthioDrive, CarGebeya, Ethiocar  
**Methods evaluated:** static HTML, dynamic browser automation, public API

## Executive result

No end-to-end scraper was successfully executed in this environment. The direct HTTP test was attempted against all six homepages with Python Requests and failed for all six because DNS resolution was unavailable in the execution environment. This is not evidence that any target website blocked the requests.

A separate browser research tool could parse some public pages and search-indexed results. That provides page-structure reconnaissance, not raw HTML downloads or verified scraped dataset rows.

**Verified collector output from this test: 0 records.**  
**Search snippets/page text are not dataset records.**

## 1. Method matrix

Legend:
- **Promising:** useful page content was readable through the research browser; raw HTTP collector still not run.
- **Partial evidence:** search-indexed page content exposes useful listing fields; direct page retrieval failed.
- **Not verified:** no adequate page structure was inspected.
- **Not found:** no documented/public API endpoint was identified in this reconnaissance. This does not prove that no private/internal API exists.

| Source | Static HTML | Dynamic browser | Public API |
|---|---|---|---|
| AfroMekina | Partial evidence: indexed listing cards expose make/model, price, year, mileage, fuel, transmission; direct page fetch unavailable | Not verified: no Selenium/Playwright session available | Not found: no documented public listing API identified |
| Adey Market | Partial evidence: indexed category pages expose title, price, seller/source label, location, posting age; direct page fetch unavailable | Not verified: no browser automation session available | Not found: no documented public listing API identified |
| Jiji Ethiopia | Promising: browser-readable category page exposes filters, category counts and 20 listing summaries/page; raw HTTP fetch unavailable | Not verified: no Selenium/Playwright session available | Not found: no documented public listing API identified |
| EthioDrive | Not verified: direct page open failed in research browser; local direct HTTP failed DNS | Not verified | Not found |
| CarGebeya | Promising: browser-readable homepage exposes car navigation, make/model/city/price/condition filters; detail route did not open | Not verified: no Selenium/Playwright session available | Not found |
| Ethiocar | Promising: browser-readable homepage exposes multiple vehicle cards with make/model/year/price/fuel/transmission/mileage/condition/location | Not verified: no Selenium/Playwright session available | Not found |

## 2. Source-specific evidence and blockers

### AfroMekina
- Listing page: https://afromekina.com/cars
- Search-indexed listing fields include make/model, ETB price, year, mileage, fuel and transmission.
- Example cards show Toyota, Suzuki, BYD and Hyundai vehicles.
- Direct page and robots.txt opens failed in the research browser.
- Local Python Requests failed DNS resolution.
- Terms/robots policy for this exact domain were not verified.
- No API documentation or endpoint was identified.
- **Conclusion:** static extraction is technically plausible based on indexed card structure, but not tested against downloaded HTML; permission remains unknown.

### Adey Market
- Listing page: https://adey-market.com/categories/cars
- Indexed category pages expose title/description, price, source platform (e.g. Telegram/TikTok), shop/seller label, location and posting age.
- Adey Market's privacy notice says it aggregates public listings from Telegram, shop websites, Instagram business accounts, YouTube and TikTok; it says shop websites are read respecting robots.txt and terms, and seller listings may be retained for up to 90 days.
- That privacy notice describes Adey Market's own collection practices. It does not grant E-CAR INTEL permission to copy Adey Market's database or its underlying seller content.
- Direct category page and robots.txt opens failed in the research browser.
- Local Python Requests failed DNS resolution.
- No documented public API was identified.
- **Conclusion:** indexed listing text exists, but collection of Adey Market results is not approved by this investigation; the site is an aggregator and underlying source rights/terms need careful review.

### Jiji Ethiopia
- Listing page: https://jiji.com.et/cars
- Browser-readable category page exposed filters for make, year, condition, drivetrain, transmission, mileage, body, color, engine size, fuel and features.
- The inspected page displayed 20 listing summaries and pagination, with a displayed total of 20,387 results at the time of that crawl. Counts are time-sensitive and should not be treated as a stable dataset size.
- A listing detail link was present, but the browser tool could not open the detail page.
- Jiji terms: https://jiji.com.et/rules.html
- Clauses 7.16 and 7.17 state that users may not copy/modify/distribute another user's User Content without that user's consent and may not harvest or otherwise collect user information, including email addresses and phone numbers, without consent.
- robots.txt did not load in the research browser; local Python Requests failed DNS resolution.
- No documented public API was identified.
- **Conclusion:** strong page-data structure, but do not bulk-copy listings without the relevant consent/authorization. Exclude seller contact details regardless.

### EthioDrive
- Homepage: https://ethiodrive.com/
- Earlier reconnaissance found indexed homepage cards and a sell form with structured vehicle fields.
- In this round, direct page open and robots.txt retrieval failed; local Python Requests failed DNS resolution.
- Terms, robots rules, raw HTML and API endpoints remain unverified.
- **Conclusion:** not enough evidence in this test to label any method working.

### CarGebeya
- Homepage: https://www.cargebeya.com/
- Browser-readable homepage exposes Cars navigation and filters for brand, model, city, price range and condition.
- City filter includes Addis Ababa and Debre Birhan among many Ethiopian cities.
- /buy-cars detail/category route did not open in the research browser.
- Terms and privacy links were visible but policy page retrieval failed.
- robots.txt failed to load in the research browser; local Python Requests failed DNS resolution.
- No documented public API was identified.
- **Conclusion:** promising static HTML candidate, but listing/detail extraction, terms and robots policy are not verified.

### Ethiocar
- Homepage: https://ethiocar.net/
- Browser-readable homepage exposes recent vehicle cards with make/model, year, ETB price, fuel, transmission, mileage, seats, condition, horsepower and location.
- Individual listing link was visible, but detail page did not open in the research browser.
- Privacy page was previously visible through indexed content, but exact automated collection permission was not found.
- robots.txt failed to load in the research browser; local Python Requests failed DNS resolution.
- No documented public API was identified.
- **Conclusion:** strongest visible vehicle-card field coverage in this round, but direct extraction, terms and robots status remain unverified.

## 3. Direct network test

A Python Requests test attempted one homepage request per source:

- https://afromekina.com/cars
- https://adey-market.com/categories/cars
- https://jiji.com.et/cars
- https://ethiodrive.com/
- https://www.cargebeya.com/
- https://ethiocar.net/

All six failed with NameResolutionError / Temporary failure in name resolution.

This is a limitation of the current execution environment. It is not evidence of CAPTCHA, anti-bot blocking, IP blocking, HTTP 403, or any target-site refusal.

## 4. What was and was not actually tested

| Test | Result |
|---|---|
| Search-index/page text reconnaissance | Completed for 5 of 6 sources; EthioDrive direct page did not open in this round |
| Browser-readable category/homepage content | Jiji, CarGebeya, Ethiocar |
| Direct HTTP homepage request from collector environment | Failed DNS for all 6 |
| robots.txt direct retrieval | Not verified for all 6 |
| Selenium/Playwright dynamic browser session | Not run; no browser automation runtime available |
| Public API documentation/endpoint discovery | No public API identified |
| Raw listing HTML downloaded by collector | 0 |
| Listing parser run | 0 |
| Verified scraped rows | 0 |
| Permission to bulk collect confirmed | 0 sources |

## 5. Recommended next tests on the user's Windows machine

Run scripts/alternative_source_probe.ps1 from the main branch to test homepage and robots/policy connectivity from the user's network. If direct requests succeed, the next stage should be a controlled one-page inspection, not bulk crawling:

1. Save one permitted listing/category page's HTML per source.
2. Inspect its DOM and identify listing-card selectors and detail links.
3. Check whether pagination is ordinary links, query parameters, JavaScript, or a JSON request.
4. Only if site terms/permission allow it, run a low-rate sample collector.
5. Keep API tests to documented/authorized endpoints. Do not reverse-engineer private endpoints or bypass access controls.
6. Preserve source URL and collection timestamp; exclude phone numbers, email addresses and other seller personal data.

## 6. Decision

No source can yet be marked **fully working** for any of the three methods. Jiji, CarGebeya and Ethiocar are the strongest candidates for a static-HTML prototype based on browser-readable content. AfroMekina and Adey Market have useful indexed listing evidence, but direct page access could not be tested. No dynamic-browser or API method has been demonstrated for any source.

The next decisive evidence must come from a direct test on a network where the six domains resolve, plus confirmation that the site's terms/permission allow the intended collection.
