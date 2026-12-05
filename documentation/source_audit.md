# Source audit and permission register

**Status: INCOMPLETE. No automated collection from the three intended marketplaces is currently approved.** Page visibility is not permission to copy, aggregate or republish listing content.

## Official intended sources

### 1. AfroMekina
- Canonical URL: https://www.afromekina.com/
- Investigation date: 2026-12-05
- Evidence: public search indexing identifies it as an Ethiopian car marketplace. Direct page HTML/DOM was not obtained in the isolated environment.
- robots.txt: https://www.afromekina.com/robots.txt — could not be retrieved through the available research browser.
- Terms/privacy: no current applicable terms were verified.
- Static/dynamic behavior: not established; inspect only after authorization.
- Permission: **NOT CONFIRMED**.
- Difficulty: low for identifying the marketplace; unknown for actual extraction because HTML, selectors and runtime were not tested.
- Decision: **PENDING**. Contact the operator for written academic-research permission and allowed fields/request rate before automated collection.

### 2. Adey Market
- Cars category: https://adey-market.com/categories/cars
- Privacy notice: https://adey-market.com/privacy
- Investigation date: 2026-12-05
- Evidence: the current privacy notice describes Adey Market as a search engine for Ethiopian sellers' public listings. It says listings may originate from public Telegram channels, shop websites, Instagram business accounts, YouTube and TikTok. Listings link back to the original source and can be removed by sellers.
- Additional proposal research supplied by the team states that Adey Market's terms prohibit bulk collection. Current terms URL and exact clause still need direct verification; do not treat this as resolved.
- robots.txt: https://adey-market.com/robots.txt — could not be retrieved through the available research browser.
- Third-party rights: a public listing on Adey Market may contain content owned or supplied by another seller/platform. Permission from Adey alone may not resolve all rights.
- Permission: **NOT CONFIRMED; HOLD**.
- Difficulty: public search results expose listing snippets, but direct category HTML/DOM, selectors, pagination and permitted extraction scope were not tested.
- Decision: obtain written authorization from Adey and clarify rights/permission for the underlying listing content before collection. Do not bulk-crawl the index or mirror listing text/images.

### 3. Jiji Ethiopia
- Vehicle category starting point: https://jiji.com.et/am/addis-ababa/cars
- Terms: https://jiji.com.et/rules.html
- Privacy policy: https://jiji.com.et/privacy.html
- Investigation date: 2026-12-05
- Evidence: Jiji's terms state users must not copy, modify or distribute other users' User Content without the respective user's consent (clause 7.16). Clause 7.17 prohibits harvesting or otherwise collecting information about users, including email addresses and phone numbers, without consent.
- robots.txt: https://jiji.com.et/robots.txt — could not be retrieved through the available research browser.
- Permission: **NOT CONFIRMED**.
- Static/dynamic behavior: not tested. Do not infer a public API from page behavior.
- Difficulty: the main obstacle is content-owner consent and platform permission, not a proven technical block.
- Decision: **NO AUTOMATED COLLECTION** unless the platform and relevant content owners provide appropriate permission. Do not collect seller phone numbers, emails, usernames or other personal contact details.

## Three-method branch mapping
The branches represent methods, not a claim that all three sites can be scraped:
- Static branch: AfroMekina is the first candidate, pending approval and direct HTML inspection.
- Dynamic branch: Adey Market is a candidate only after written authorization and clarification of underlying seller-content rights.
- API branch: no official public API has been verified for AfroMekina, Adey Market or Jiji Ethiopia. The NHTSA vPIC sample in that branch is only a supplementary vehicle-reference dataset, not Ethiopian listing data. Do not label it as an API from one of the three target sources.
- Jiji remains an intended comparison source but is held until content-owner and platform permissions are resolved.

## Execution environment finding
Direct outbound HTTPS from the isolated execution container previously failed DNS resolution for the candidate sites and API host. This is an environment/network limitation, not evidence that any source blocked or rejected the scraper. The research browser could view some indexed listing information and policy pages. No CAPTCHA or anti-bot challenge was encountered in the inspected evidence.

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
