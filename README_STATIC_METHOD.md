# Static HTML collection branch — AfroMekina candidate

## Intended source
AfroMekina: https://www.afromekina.com/

This branch is the static-method work area. It does not establish that AfroMekina permits automated collection.

## Investigation result (2026-12-05)
Public search indexing identifies AfroMekina as an Ethiopian car marketplace. The research browser redirected to the canonical www host but returned no readable page lines. Direct HTTP HTML, DOM structure, listing cards, pagination and CSS selectors were not inspected in the isolated execution environment.

## Difficulty encountered
- Finding the source: low. The marketplace and canonical domain are identifiable.
- Actual static HTML extraction: unknown/not tested. Direct outbound DNS resolution failed in the isolated container, so no raw HTML or listing records could be fetched or saved.
- Terms/robots difficulty: unresolved. Current applicable terms and https://www.afromekina.com/robots.txt could not be retrieved by the available research browser.
- Permission: not confirmed. Public visibility is not consent to copy or republish listings.
- Collected records: 0. No synthetic or manually invented rows were added.

## Safety gate
The example config sets terms_approved to false. Do not enable collection until your team has checked current terms and robots.txt, obtained written permission where required, and documented teacher approval. Do not guess selectors or bypass access controls.

## Run only after approval
Install requests and beautifulsoup4. Inspect the permitted HTML manually, update the config selectors, then run scraper/static_scraper.py.

## Outcome
Source target: AfroMekina.
HTML fetch/parse tested: no.
Terms/robots verified: no.
Permission confirmed: no.
Records collected: 0.
Status: pending source approval and local network/DOM inspection.
