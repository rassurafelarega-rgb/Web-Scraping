# E-CAR INTEL

An Ethiopian multi-source used-car comparison and recommendation portal using web scraping and data analytics.

Course: Web Technologies and Web Scraping (DaSc4142), Debre Berhan University. Team capstone: maximum five members.

## Status
Initial reconnaissance of the three intended marketplaces has begun. Search-indexed pages expose real listing fields and examples, but **direct scraper runs have not succeeded and no dataset rows have been committed**. Do not describe this as a completed scraping project. Current blocker is the isolated execution environment's DNS/network failure plus unresolved source permissions—not a proven anti-bot block.

## Official intended marketplace sources
1. **AfroMekina** — https://afromekina.com/cars
2. **Adey Market** — https://adey-market.com/categories/cars
3. **Jiji Ethiopia** — https://jiji.com.et/cars

Do not substitute Cars45 or ethioCars.

## Initial source findings (2026-12-05)
- **AfroMekina:** indexed listing pages expose make/model, ETB price, year, mileage, fuel, transmission, condition and location. A listing page excerpt showed inconsistencies between displayed structured mileage/price and seller description; raw values must be retained and manually quality-checked. Direct HTML extraction and current permission/robots checks remain pending.
- **Adey Market:** indexed car pages expose offer price, source platform, shop/channel, location and relative posting time. Its privacy notice describes an aggregator of public seller listings and says it links to originals. This creates third-party content and provenance considerations; permission for our collection is not confirmed.
- **Jiji Ethiopia:** category pages are readable and show car listings/filter data. Its terms clauses 7.16–7.17 require the respective user's consent to copy/modify/distribute user content and to collect user information. Automated collection is held pending appropriate consent.

See [source audit](documentation/source_audit.md) for evidence and the exact current limitations.

## Collection status
- Direct HTML/browser scraper records: **0**
- Verified Ethiopian listing rows in project dataset: **0**
- API from any of the three target sources: **not verified**
- CAPTCHA or anti-bot challenge encountered: **none observed**
- Container DNS failure: observed; this is not evidence of a website block.

## Teacher rubric — 30 marks
| Area | Marks | Evidence |
|---|---:|---|
| Static, dynamic and API scraping plus responsible resilience | 8 | Approved collection methods, API, pagination/interaction, rate limits, backoff and logs |
| Cleaning and feature engineering | 6 | Audited transformations and at least two validated derived features |
| Database and retrieval | 5 | MySQL/MongoDB, keys, parameterized queries and aggregations |
| External merge and Data Science | 6 | Defensible join, match-rate validation, database-backed analysis and 3+ visualizations |
| Best practices and reporting | 5 | Reproducibility, source audit, notebook, executive brief, contribution and AI logs |

The 300–500 record target is a project target, not a claim of collected data.

## Three method branches
- [Static method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/static-method) — AfroMekina candidate; direct HTML selectors and permission unverified.
- [Dynamic method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/dynamic-method) — Adey Market candidate; rendering and third-party content permission unverified.
- [API method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/api-method) — no target-source API verified. NHTSA reference sample is supplementary only.
- Jiji is held pending consent required by its terms.

## Architecture
Approved static HTML + approved JS-rendered interface + approved public API -> immutable raw extracts/logs -> team-authored cleaning/features -> MySQL -> validated external dataset merge -> analysis notebook and Flask portal -> technical report and executive brief.

## Windows PowerShell setup
1. Install Python 3.11+ and MySQL 8.x.
2. Clone: `git clone https://github.com/rassurafelarega-rgb/Web-Scraping.git`; then `cd Web-Scraping`.
3. Run: `py -3.11 -m venv .venv`; ` .\.venv\Scripts\Activate.ps1`; `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and configure local MySQL credentials. Never commit `.env`.
5. Create schema with: `Get-Content .\database\database_setup.sql | mysql -u root -p`.
6. Run: `python run.py`. Open http://127.0.0.1:5000. The portal shows an honest empty state until genuine listing records are loaded.

## Work order
1. Obtain written permission and teacher approval; review current terms, robots.txt, privacy, copyright and content-owner rights.
2. From a network-enabled environment, test a single permitted page and inspect actual HTML/browser/API behavior.
3. Collect only approved fields at an approved rate, preserving raw extracts, canonical listing URL, source name and UTC collection time.
4. Team-authored cleaning/features with before/after counts and duplicate handling.
5. Complete MySQL loading, uniqueness, parameterized filters and aggregations.
6. Merge an external dataset with justified key and report match rate.
7. Connect actual database records to search, detail, compare and explainable recommendations.
8. Complete reports, logs, clean setup test and individual technical walkthrough.

## Academic integrity and AI acknowledgment
The teacher permits AI for learning, debugging, syntax checking, brainstorming and refactoring existing student-authored work when disclosed. The teacher prohibits AI-generated end-to-end scraping, cleaning or database pipelines submitted as the team's own, fabricated data, AI-generated analysis represented as student analysis, and code team members cannot explain. Your team must understand, validate and document the assessed source-specific logic.

AI assistance includes repository scaffolding, documentation, source reconnaissance, collector templates and supplementary API reference sample extraction. Review `documentation/ai_acknowledgment.md` and add further material assistance and team verification.

Never invent listings, prices, source URLs, collection counts or findings. Avoid unnecessary personal data. Preserve provenance. Asking prices are not sale prices. Report missingness, source bias, match rates and limitations. Current tests cover only starter application logic, not rubric completion.
