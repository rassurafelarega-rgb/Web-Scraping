# Alternative Ethiopian Vehicle Source Investigation

**Research date:** 2026-12-05  
**Purpose:** Evaluate EthioDrive, CarGebeya, and Ethiocar as possible replacement sources for E-CAR INTEL.  
**Important:** This is reconnaissance, not a completed scrape. Search-indexed snippets and browser-rendered page content are not counted as collected dataset records.

## Executive decision

| Source | Public listing data observed | Listing detail pages | Terms / permission | robots.txt | Decision |
|---|---|---|---|---|---|
| EthioDrive | Yes, structured homepage cards | Not fully inspected | Privacy policy found; no explicit third-party scraping authorization found | Not verified | Highest-priority candidate; hold bulk collection |
| CarGebeya | Yes, homepage lists many cars and links | Links observed; detail route failed to open in research browser | Terms and privacy links exist, but contents could not be retrieved | Not verified | Second-priority candidate; hold bulk collection |
| Ethiocar (ethiocar.net) | Yes, listing sections and search controls visible in indexed homepage | Not inspected | Privacy policy found; no explicit third-party scraping authorization found | Not verified | Third-priority candidate; hold bulk collection |

No source is currently confirmed as permission-free for automated collection. Public visibility, search indexing, or a permissive-looking robots file is not a license to reproduce user listings.

## 1. EthioDrive

- Homepage: https://ethiodrive.com/
- About: https://ethiodrive.com/about
- Privacy: https://ethiodrive.com/privacy
- Observed fields in public homepage cards: make, model, year, price (Br), mileage, fuel, transmission, location, listing type (dealer/private seller), and dealer/shop label.
- About page states listings are reviewed before publication and describes verified dealers.
- Privacy page says car listings and photos are posted by users and public listing details are visible to everyone. It does not itself grant third parties a right to bulk collect or republish those listings.
- A sell form indicates structured fields including make, model, year, condition, mileage, body type, fuel, transmission, drive type, color, origin, price and area.
- Terms page was not located/verified in this research.
- https://ethiodrive.com/robots.txt could not be retrieved through the research browser. Direct HTTP requests from the current execution environment failed at DNS resolution.
- No API endpoint or underlying DOM/network schema has been verified.

**Assessment:** strongest data-field fit. Do not run bulk extraction until terms/permission and robots status are resolved and the page structure is inspected from a working network.

## 2. CarGebeya

- Homepage: https://www.cargebeya.com/
- Cars route linked from homepage: https://www.cargebeya.com/buy-cars
- Terms link observed at: https://www.cargebeya.com/en/p/conditions
- Privacy link observed at: https://www.cargebeya.com/en/p/privacy-policy
- Homepage exposes recent car listing links and filters for brand, model, city, price range and condition.
- Observed listing-card fields include make/model, year, price, city, and sometimes mileage.
- Homepage lists many Ethiopian cities and vehicle categories, making it a promising source for geographical and categorical coverage.
- Terms and privacy links were present, but both pages failed to load in the research browser; their content and any automated-access rules remain unknown.
- The /buy-cars route failed to load in the research browser.
- https://www.cargebeya.com/robots.txt could not be verified. Direct HTTP requests from the current execution environment failed at DNS resolution.
- No API endpoint or underlying DOM/network schema has been verified.

**Assessment:** promising structured classifieds site, but do not scrape until terms and robots are read and a working client can inspect a small permitted page sample.

## 3. Ethiocar

- Homepage: https://ethiocar.net/
- Privacy: https://www.ethiocar.net/privacy
- FAQ: https://ethiocar.net/faqs
- Homepage describes listings from dealers, brokers and private sellers and offers search/browse by vehicle type, price and brand.
- Privacy policy (last updated April 1, 2026) describes personal details, car details (photos, descriptions, prices), and usage data. It explains display and user account purposes but does not authorize third-party automated collection.
- The homepage and privacy page were visible through indexed search content, but direct opens failed in the research browser.
- No current terms page was verified.
- https://ethiocar.net/robots.txt could not be verified. Direct HTTP requests from the current execution environment failed at DNS resolution.
- No API endpoint or underlying DOM/network schema has been verified.

**Assessment:** potentially useful, but less technically verified than EthioDrive and CarGebeya.

## Technical collection attempt and limitation

A minimal HTTP probe was attempted against the homepage and /robots.txt for all three domains from the current execution environment. All six requests failed with DNS name-resolution errors (NameResolutionError). This is a limitation of this execution environment; it is not evidence that the websites blocked the requests.

The research browser could read/index portions of public pages, but that is not equivalent to a direct HTTP scrape. No page HTML was downloaded by the collector, no listing parser was run, and no verified records were added to the dataset.

**Verified scraper-collected records from these three sources: 0.**

## Safe next steps

1. Run the provided local PowerShell source probe from a normal Windows internet connection to retrieve HTTP status, redirects, robots.txt, and a small homepage response.
2. Manually inspect the terms pages and ask the operators for written academic permission if the terms are silent or unclear.
3. If authorized, inspect one listing page per source and document the actual HTML/API structure before implementing a rate-limited collector.
4. Store only necessary vehicle facts and provenance fields (source name, source URL, collection timestamp). Exclude seller phone numbers, email addresses, names, and other personal data.
5. Keep each method branch separate and report actual method feasibility. Do not label indexed snippets or manually copied examples as scraped data.

## Source references

- EthioDrive homepage: https://ethiodrive.com/
- EthioDrive about: https://ethiodrive.com/about
- EthioDrive privacy: https://ethiodrive.com/privacy
- CarGebeya homepage: https://www.cargebeya.com/
- CarGebeya terms: https://www.cargebeya.com/en/p/conditions
- CarGebeya privacy: https://www.cargebeya.com/en/p/privacy-policy
- Ethiocar homepage: https://ethiocar.net/
- Ethiocar privacy: https://www.ethiocar.net/privacy
- Ethiocar FAQ: https://ethiocar.net/faqs
