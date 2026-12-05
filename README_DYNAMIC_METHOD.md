# Dynamic JavaScript collection branch — ethioCars candidate

## Investigation result
The ethioCars vehicle page exposes search/filter controls and popular make/region counts, but the indexed page view reports **“Failed to load listings.”** This is consistent with listings being loaded separately by client-side JavaScript or an API, but it does not prove the implementation. Browser inspection is required before choosing selectors or a network endpoint.

## Difficulty encountered
- **Observed rendering difficulty: medium-to-high.** The listing shell and filters are visible, but actual listing cards were not available in the accessible page extraction. This makes it impossible to identify stable card selectors from the current evidence.
- **Selenium execution difficulty: not tested.** The isolated execution container has no outbound DNS/network access, so I could not load the site in Chrome, inspect the browser DOM or verify dynamic waits.
- **Permission/robots status: unresolved.** The site's robots.txt and terms could not be retrieved through the research browser. No automated collection permission has been established.
- Therefore **zero listing records were collected** on this branch. No fake or manually invented rows were created.

## Safety gate
The example config sets `terms_approved: false` and placeholder selectors. Do not enable until current terms, robots.txt and teacher/source approval are documented. If CAPTCHA, authentication, rate limits or access denial appear, stop and log the event. Do not bypass them.

## Run only after approval
```powershell
pip install selenium
# Install a compatible Chrome browser and ChromeDriver/Selenium Manager support
# Update configs/dynamic_source.example.json after inspecting the approved page
python scraper/dynamic_scraper.py
```
The collector waits for a configured listing-card selector, extracts at most 50 cards from one page and writes the rendered HTML, CSV and run manifest. It does not paginate or evade controls.

## Source
https://ethiocars.com/cars

## Result
**Listing page shell visible:** yes.  
**Dynamic listing cards observed:** no.  
**Selenium run tested:** no (outbound DNS unavailable here).  
**Terms/robots verified:** no.  
**Permission to scrape confirmed:** no.  
**Records collected:** 0.  
**Current status:** candidate only; blocked pending permission and browser inspection.
