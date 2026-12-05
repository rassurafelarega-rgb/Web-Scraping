# Source audit and permission register

**Status: INCOMPLETE. Initial source inspection has begun, but no direct scraper run or approved bulk collection has succeeded.** Search-indexed page content is useful for identifying page structure and sample fields; it is not counted as a dataset scraped by our collectors.

## Official intended sources

### 1. AfroMekina
- Canonical listing page: https://afromekina.com/cars
- Toyota category: https://afromekina.com/cars/toyota
- Investigation date: 2026-12-05
- Fresh public search-index evidence shows a vehicle listing catalogue with make/model, ETB asking price, year, mileage, fuel, transmission and links to details. The indexed cars page showed multiple listings; a specific indexed listing example was `https://afromekina.com/cars/toyota-corolla-2003-13249` (2003 Toyota Corolla, ETB 3,500,000, automatic, petrol, Abnet/Addis Ababa; listing text itself contained a different 3,450,000 ETB price, so the record needs manual verification before use).
- Another indexed listing: `https://afromekina.com/cars/toyota-5l-2002-14904` (2002 Toyota 5L, ETB 3,900,000, manual, diesel; mileage shown as 0 km in structured specs but N/A in description). This discrepancy demonstrates why raw values and quality flags must be preserved.
- Direct HTML fetch and DOM inspection: **not completed**. The web research index can display excerpts, but opening the exact pages through the browser returned internal errors.
- robots.txt: https://afromekina.com/robots.txt — retrieval failed; current terms/privacy and automated-collection permission not verified.
- Permission: **NOT CONFIRMED**.
- Difficulty: listing fields are discoverable from indexed page content, but direct request/HTML collection and selector validation are blocked by the isolated execution environment's DNS failure. This is not evidence of a website block.
- Decision: do not run bulk collection until current terms/robots and permission are verified. A small, non-republished research sample may be considered only after source/instructor permission is established.

### 2. Adey Market
- Cars category: https://adey-market.com/categories/cars
- Current indexed location page: https://adey-market.com/categories/cars/in/addis-ababa
- Privacy notice: https://adey-market.com/privacy
- About: https://adey-market.com/about
- Investigation date: 2026-12-05
- Current indexed search results show car offers with source platform (e.g. Telegram/TikTok), asking price, shop/channel name, city and relative posting time. A recent indexed page showed 10,712+ Addis Ababa offers and 24 offers per page, but the total/page count varies between crawls and must not be treated as a stable count.
- The privacy notice (as of 22 October 2026) describes Adey as a search engine for Ethiopian sellers' public listings; says it reads public Telegram channels, shop websites (respecting robots.txt and their terms), Instagram business accounts, YouTube and TikTok; each result links to the original; and listings read from public posts are deleted after up to 90 days. The About page says listing fields are shown as supplied by the seller, with a link to the original.
- Important: Adey is an aggregator. A result may originate from a third-party seller/channel. Adey's own public visibility does not grant us permission to copy or bulk collect underlying seller content.
- Direct page HTML/DOM and terms of use: not inspected successfully. robots.txt retrieval failed.
- Permission: **NOT CONFIRMED**. Written authorization from Adey and clarity on third-party source permissions are needed.
- Difficulty: search result excerpts expose useful fields, but direct page extraction and browser/JS behavior are untested; content provenance and rights add medium-to-high complexity.
- Decision: hold bulk collection until authorization and permitted fields/scope are confirmed. Prefer Adey's own documented export or permissioned feed if offered.

### 3. Jiji Ethiopia
- Cars category: https://jiji.com.et/cars
- Terms: https://jiji.com.et/rules.html
- Investigation date: 2026-12-05
- The public category page is readable through the research browser and exposes filter counts, makes, prices and listing snippets. A current indexed result showed listings such as Suzuki Dzire 2021, BYD E2 2025 and Toyota Carina E 1995.
- Terms clauses 7.16 and 7.17 state users must not copy, modify or distribute another user's User Content without that user's consent, and must not harvest or otherwise collect information about users (including email addresses and phone numbers) without consent.
- Direct page access for research is not equivalent to consent to copy the listings. No platform authorization or seller/content-owner consent is documented.
- robots.txt retrieval failed.
- Permission: **NOT CONFIRMED**.
- Decision: **NO AUTOMATED COLLECTION OR REPRODUCTION OF USER LISTINGS** unless the platform and relevant content owners authorize it. No seller names, phone numbers, emails, usernames or other personal contact details should enter the dataset.

## Initial collection attempt log (2026-12-05)
- Research-browser search was used to inspect public listing pages and identify fields/URLs. This is source reconnaissance, not a direct scraper run and not counted as scraped records.
- Direct Python HTTPS request from the execution container to AfroMekina failed at DNS resolution (`Temporary failure in name resolution`). Earlier attempts against other domains in this isolated environment had the same issue.
- Exact page opens for AfroMekina and Adey Market also returned internal browser errors; Jiji's category and terms pages were readable through the browser.
- robots.txt retrieval failed for all three domains in this environment.
- No CAPTCHA, login wall or anti-bot challenge was observed. No access-control bypass was attempted.
- Direct HTML records successfully scraped by our code: **0**.
- Verified dataset rows committed: **0**.
- Do not describe the DNS failure as a website block or claim that any scraper is working.

## Three-method branch mapping
- Static branch: AfroMekina candidate. Actual HTML and selectors still need to be inspected from a machine with network access and after permission checks.
- Dynamic branch: Adey Market candidate. Do not assume Selenium is required; inspect normal page rendering first after permission checks.
- API branch: no documented official API/data feed verified for AfroMekina, Adey Market or Jiji. NHTSA vPIC is only supplementary vehicle-reference data, not an API from the target sources.
- Jiji is held from automated collection because its terms require user consent for copying User Content and collecting user information.

## Audit template for future source approval
- Source name and canonical URL:
- Date/time checked and reviewer:
- Terms URL and relevant section:
- robots.txt URL and relevant directives:
- Privacy/data-protection concerns:
- Content-owner permission:
- Static HTML accessible? Evidence:
- JS-rendered interface suitable for Selenium? Evidence:
- Pagination / request behavior:
- Official API or documented export? Evidence:
- Rate limits, attribution and license:
- Permission required? Contact and response:
- Teacher approval and date:
- Decision: approved / rejected / permission required / pending:
- Allowed fields, scope, request rate and retention:
- Evidence files/links:

## Stop conditions
Stop and log access denied, CAPTCHA, authentication requirements, rate limits or other anti-automation controls. Do not rotate identities, evade restrictions or scrape personal contact details. Seek permission or use an approved alternative. Do not label a static page as dynamic or substitute an unrelated API for a target-source API.
