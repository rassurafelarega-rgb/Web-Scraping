# Dynamic JavaScript collection branch — Adey Market candidate

## Intended source
Adey Market cars: https://adey-market.com/categories/cars

This branch is the dynamic-method work area. It does not establish that automated extraction from Adey Market or its underlying sellers is permitted.

## Investigation result (2026-12-05)
Adey Market's privacy notice describes the service as a search engine for Ethiopian sellers' public listings. It says listings may originate from public Telegram channels, shop websites, Instagram business accounts, YouTube and TikTok, and that each result links to its original source. This means listing text, photos and other material may belong to third-party sellers/platforms.

The team's source proposal also records a bulk-collection restriction in Adey Market's terms. The current terms page and exact clause still need direct verification. The research browser could not load the cars category directly, and no browser DOM, listing card, pagination or JavaScript behavior was inspected.

## Difficulty encountered
- Source interpretation: medium. Adey Market is an aggregator, so its visible listings may be third-party content rather than Adey's own material.
- Dynamic rendering: unknown/not tested. There is not enough evidence to assert that Selenium is required. Browser inspection was not completed.
- Terms/robots: unresolved. https://adey-market.com/robots.txt could not be retrieved through the available research browser; current terms and bulk-use permission need direct confirmation.
- Permission: not confirmed. Written authorization from Adey and clarification of underlying content-owner rights are required before collection.
- Collected records: 0. No synthetic or manually invented rows were added.

## Safety gate
The example config sets terms_approved to false. Do not enable until the source has expressly authorized the intended collection scope, any third-party content rights are resolved, robots.txt is checked, and teacher approval is documented. Do not mirror images, descriptions or seller personal details without authorization. Stop on CAPTCHA, login requirements, access denial or rate limiting.

## Run only after approval
Install selenium, install Chrome and use Selenium Manager or a compatible driver. Inspect the approved page in a normal browser and configure stable selectors before running scraper/dynamic_scraper.py.

## Outcome
Source target: Adey Market.
Dynamic listing cards observed: no.
Selenium run tested: no.
Terms/robots verified: no.
Permission confirmed: no.
Records collected: 0.
Status: hold pending written authorization, rights clarification and browser inspection.
