# E-CAR INTEL

An Ethiopian multi-source used-car comparison and recommendation portal using web scraping and data analytics.

Course: Web Technologies and Web Scraping (DaSc4142), Debre Berhan University. Team capstone: maximum five members.

## Status
The repository has a three-branch method investigation and a limited API reference-data sample. It is **not a completed or fully tested scraping project**: no Ethiopian listing records have been collected, and permission/runtime validation for the three intended marketplaces remains unresolved. The portal foundation is not production-ready.

## Official intended marketplace sources
The team's intended sources are exactly:
1. **AfroMekina** — https://www.afromekina.com/
2. **Adey Market** — https://adey-market.com/categories/cars
3. **Jiji Ethiopia** — https://jiji.com.et/am/addis-ababa/cars

These are source targets, not a claim that automated extraction is approved. The source audit records the current evidence and stop conditions. Do not substitute Cars45 or ethioCars.

## Teacher rubric — 30 marks
| Area | Marks | Evidence |
|---|---:|---|
| Static, dynamic and API scraping plus responsible resilience | 8 | Approved collection methods, API, pagination/interaction, rate limits, backoff and logs |
| Cleaning and feature engineering | 6 | Audited transformations and at least two validated derived features |
| Database and retrieval | 5 | MySQL/MongoDB, keys, parameterized queries and aggregations |
| External merge and Data Science | 6 | Defensible join, match-rate validation, database-backed analysis and 3+ visualizations |
| Best practices and reporting | 5 | Reproducibility, source audit, notebook, executive brief, contribution and AI logs |

The team checklist targets 300–500 genuine usable Ethiopian listing records. This is a target, not a claim of collected data.

## Three method branches
The branches represent **methods**, not permission to collect from every source:
- [Static method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/static-method) — candidate source: AfroMekina; current permission, robots policy and HTML selectors unverified.
- [Dynamic method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/dynamic-method) — candidate source: Adey Market; terms/robots need verification and the site's own privacy notice says it aggregates third-party seller listings.
- [API method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/api-method) — no official public API has been verified for AfroMekina, Adey Market or Jiji. The existing NHTSA sample is supplementary vehicle-reference data only, not Ethiopian listings and not a substitute for an API from one of the target sites.
- Jiji Ethiopia remains a target marketplace, but its terms say users may not copy/modify/distribute other users' content without that user's consent and may not collect users' personal information without consent. No Jiji collection is enabled.

## Current source-validation findings (2026-12-05)
| Source | What is known | Current decision |
|---|---|---|
| AfroMekina | Vehicle marketplace is reachable through public search indexing; direct HTML/DOM, robots.txt and current applicable terms could not be verified in this environment. | **PENDING** — no automated collection until permission/terms/robots and selectors are verified. |
| Adey Market | Its privacy notice describes a search engine that indexes public seller listings from Telegram, TikTok, Instagram and shop websites. The team's proposal/source research also flags a bulk-collection restriction. | **HOLD** — obtain written authorization and confirm the permitted scope, including rights in third-party listing content. |
| Jiji Ethiopia | Terms prohibit copying, modifying or distributing another user's content without that user's consent, and prohibit harvesting user information without consent. | **NO COLLECTION** unless the relevant seller/content-owner and platform permissions are obtained. Exclude phone numbers, emails and other personal contact data. |

Robots files for the three target domains could not be retrieved by the available research browser. That is **not** evidence that the sites blocked a scraper. No CAPTCHA or anti-bot challenge was encountered in the research evidence. Direct outbound DNS from the isolated execution container previously failed; that is an execution-environment limitation, not a source-site block.

## Difficulty and evidence policy
Report each method's actual difficulty separately from permission status:
- Static: source HTML and stable selectors have not been inspected; runtime not tested.
- Dynamic: Selenium/browser rendering and selectors have not been tested on an authorized target.
- API: no official API for the three target marketplaces is verified. NHTSA vPIC is only an external reference catalogue and its full local collector run was not verified.
Never describe an untested method as working. Never report a nonzero listing count unless it comes from preserved, verifiable raw responses.

## Architecture
Approved static HTML + approved JS-rendered interface + approved public API -> immutable raw extracts/logs -> team-authored cleaning/features -> MySQL -> validated external dataset merge -> analysis notebook and Flask portal -> technical report and executive brief.

## Layout
- app/: Flask portal foundation, templates and services
- scraper/: method-specific collectors and student-owned pipeline interfaces
- configs/: source-specific selectors and explicit approval gates
- database/: MySQL starter schema and query examples
- data/: API sample plus local raw, external and processed data
- notebooks/: analysis notebook requirements
- documentation/: source audit, data dictionary, cleaning, contribution and AI logs
- reports/: executive-summary template
- tests/: starter application tests

## Windows PowerShell setup
1. Install Python 3.11+ and MySQL 8.x.
2. Clone: `git clone https://github.com/rassurafelarega-rgb/Web-Scraping.git`; then `cd Web-Scraping`.
3. Run: `py -3.11 -m venv .venv`; ` .\.venv\Scripts\Activate.ps1`; `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and configure local MySQL credentials. Never commit `.env`.
5. Create schema with: `Get-Content .\database\database_setup.sql | mysql -u root -p`.
6. Run: `python run.py`. Open http://127.0.0.1:5000. The portal shows an honest empty state until genuine listing records are loaded.

## Work order
1. Obtain written/source and teacher approval for the three intended marketplaces; review current terms, robots.txt, privacy, copyright and content-owner rights.
2. Run a small authorized pilot for each approved method; inspect the actual HTML/browser/API behavior before writing selectors.
3. Collect 300–500 genuine records only if feasible and authorized.
4. Team-authored cleaning and at least two defensible features; report before/after counts.
5. Complete MySQL loading, uniqueness, parameterized filters and aggregations.
6. Retrieve records from MySQL, merge with the external dataset using a justified key, report match rates and execute notebook.
7. Connect actual database records to search, detail, compare and explainable recommendations.
8. Complete reports, logs, clean setup test and individual technical walkthrough.

## Academic integrity and AI acknowledgment
The teacher permits AI for learning, debugging, syntax checking, brainstorming and refactoring existing student-authored work when disclosed. The teacher prohibits AI-generated end-to-end scraping, cleaning or database pipelines submitted as the team's own, fabricated data, AI-generated analysis represented as student analysis, and code team members cannot explain. This repository therefore provides scaffolding, documentation, starter interfaces and limited reference data—not a fabricated or falsely certified finished data pipeline. Your team must understand, validate and document the assessed source-specific logic.

AI assistance on 2026-12-04 and 2026-12-05 included repository scaffolding, documentation, portal foundation, collector templates and API reference sample extraction. Review `documentation/ai_acknowledgment.md` and add any further material assistance and team verification.

## Final deliverables
Completed and tested static, dynamic and API collection evidence; immutable raw and team-cleaned Ethiopian listing data; database schema and demonstrated retrieval queries; executed `notebooks/analysis_report.ipynb` with external merge/statistics/3+ visualizations; `reports/Executive_Summary.pdf`; requirements, source audit, data dictionary, cleaning report, contribution log and AI log.

Never invent listings, prices, source URLs, collection counts or findings. Avoid unnecessary personal data. Preserve provenance. Asking prices are not sale prices. Report missingness, source bias, match rates and limitations. Current tests cover only starter application logic, not rubric completion.
