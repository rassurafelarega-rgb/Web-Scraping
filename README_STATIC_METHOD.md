# Static HTML collection branch — Cars45 Ethiopia candidate

## Investigation result
The Cars45 Ethiopia listings page was visible in public indexed page results. The page view exposes listing filters and vehicle attributes such as asking price in ETB, make, model, manufacture year, condition, transmission and mileage. The page appears to expose substantial server-rendered/indexable content, making it a plausible static HTML candidate.

## Difficulty encountered
- **Observed page inspection difficulty: low-to-medium.** Search-indexed page content was readable and included listing information.
- **Actual HTTP/HTML extraction difficulty: not tested.** The isolated execution container could not resolve external hostnames (DNS resolution failure), so I could not fetch the page HTML, inspect its DOM, validate CSS selectors or save raw HTML.
- **Permission/robots difficulty: unresolved.** Attempts to open the site's robots.txt and a likely terms URL were inaccessible through the research browser. This does not mean the site blocks scraping; it means permission and directives could not be verified.
- Therefore **zero listing records were collected** on this branch. No synthetic rows were added.

## Safety gate
The example config has `terms_approved: false` and deliberately invalid selectors. Do not change these until your team has read current terms, checked robots.txt and obtained teacher/source approval. If permission is not clear, contact the site or use another approved source. Do not evade access controls.

## Run only after approval
```powershell
pip install requests beautifulsoup4
# Update configs/static_source.example.json with approved status and inspected selectors
python scraper/static_scraper.py
```
The collector is deliberately limited to one page per run. It saves raw HTML, extracted rows and a run manifest with provenance. It does not paginate.

## Source
https://www.cars45et.com/listing

## Result
**Public listing content visible:** yes.  
**Static HTML fetch/parse tested:** no (outbound DNS unavailable here).  
**Terms/robots verified:** no.  
**Permission to scrape confirmed:** no.  
**Records collected:** 0.  
**Current status:** candidate only; blocked pending source approval and local network/DOM test.
