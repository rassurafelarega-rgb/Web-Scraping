# E-CAR INTEL

An Ethiopian multi-source used-car comparison and recommendation portal using web scraping and data analytics.

Course: Web Technologies and Web Scraping (DaSc4142), Debre Berhan University. Team capstone: maximum five members.

## Status
This repository now has a three-branch method investigation and a limited API reference-data sample. It is **not a completed or fully tested scraping project**: no Ethiopian listing records have been collected, static/dynamic source permission remains unverified, and the API's full local collector run has not been verified. The portal foundation is not production-ready.

## Teacher rubric — 30 marks

| Area | Marks | Evidence |
|---|---:|---|
| Static, dynamic and API scraping plus responsible resilience | 8 | Approved collection methods, API, pagination/interaction, rate limits, backoff and logs |
| Cleaning and feature engineering | 6 | Audited transformations and at least two validated derived features |
| Database and retrieval | 5 | MySQL/MongoDB, keys, parameterized queries and aggregations |
| External merge and Data Science | 6 | Defensible join, match-rate validation, database-backed analysis and 3+ visualizations |
| Best practices and reporting | 5 | Reproducibility, source audit, notebook, executive brief, contribution and AI logs |

The team checklist targets 300–500 genuine usable Ethiopian listing records. This is a target, not a claim of collected data.

## Three method branches and difficulty encountered

Each branch was created from the same `main` baseline. The method-specific code and investigation notes are kept separate:

| Method | Branch | Candidate/source | Observed difficulty | Current outcome |
|---|---|---|---|---|
| Static HTML | [scraping/static-method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/static-method) | Cars45 Ethiopia listings | Listing content is visible in indexed page output, but actual HTML/DOM selectors, current terms and robots directives could not be verified. The isolated execution environment also failed external DNS resolution. | Generic one-page collector added; 0 records; permission and runtime test pending. |
| Dynamic JavaScript | [scraping/dynamic-method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/dynamic-method) | ethioCars vehicle search | Search/filter shell is visible, but listing results failed to load in the accessible page view. Selenium/Chrome inspection and selectors could not be tested because outbound DNS was unavailable. | Selenium one-page collector added; 0 records; dynamic rendering and permission not confirmed. |
| Public API | [scraping/api-method](https://github.com/rassurafelarega-rgb/Web-Scraping/tree/scraping/api-method) | NHTSA vPIC | Basic API response was accessible and returned 195 passenger-car makes. Model-level integration is more involved; service documents traffic rate control and coverage is US-oriented, not Ethiopian listings. | Six real make-reference rows committed; live collector added. Full local run/model extraction not verified. |

**Important interpretation:** no anti-bot block or CAPTCHA was encountered in these tests. That does not establish that the listing sites permit scraping. The static/dynamic collectors deliberately stop until terms approval is documented and robots.txt allows the request. The network/DNS failure was in the isolated environment used for this work, not evidence that the websites blocked the scraper.

Detailed evidence:
- `README_STATIC_METHOD.md` in the static branch
- `README_DYNAMIC_METHOD.md` in the dynamic branch
- `README_API_METHOD.md` in the API branch

## Source approval gate
Before collecting from an Ethiopian listings site, check current Terms of Service, robots.txt, privacy implications and technical restrictions; obtain written permission where needed; record evidence and teacher approval in `documentation/source_audit.md`. Earlier planning notes flagged AfroMekina as a candidate with permission unconfirmed; Jiji Ethiopia for user-content/privacy concerns; and Adey Market for a reported bulk-collection restriction. Re-check current terms; these are not legal determinations. Do not automate collection until approved. If blocked, stop and document; never bypass CAPTCHA, authentication or rate limits.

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
3. Run: `py -3.11 -m venv .venv`; `.\.venv\Scripts\Activate.ps1`; `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and configure local MySQL credentials. Never commit `.env`.
5. Create schema with: `Get-Content .\database\database_setup.sql | mysql -u root -p`.
6. Run: `python run.py`. Open http://127.0.0.1:5000. The portal shows an honest empty state until genuine listing records are loaded.

## Work order
1. Obtain source/teacher approval for static and dynamic sources and identify a defensible Ethiopian external dataset.
2. Run each collector from a network-enabled local environment; inspect selectors and preserve raw extracts/logs. The API collector can be run from the API branch.
3. Collect 300–500 genuine records only if feasible and authorized.
4. Team-authored cleaning and at least two defensible features; report before/after counts.
5. Complete MySQL loading, uniqueness, parameterized filters and aggregations.
6. Retrieve records from MySQL, merge with the external dataset using a justified key, report match rates and execute notebook.
7. Connect actual database records to search, detail, compare and explainable recommendations.
8. Complete reports, logs, clean setup test and individual technical walkthrough.

## Academic integrity and AI acknowledgment
The teacher permits AI for learning, debugging, syntax checking, brainstorming and refactoring existing student-authored work when disclosed. The teacher prohibits AI-generated end-to-end scraping, cleaning or database pipelines submitted as the team's own, fabricated data, AI-generated analysis represented as student analysis, and code team members cannot explain. This repository therefore provides method-specific starter collectors and gates, templates, starter schema and portal foundation—not a fabricated or falsely certified finished data pipeline. Your team must understand, validate and document the assessed source-specific logic.

AI assistance on 2026-12-04 and 2026-12-05 included repository scaffolding, documentation, portal foundation, collector templates and API reference sample extraction. Review `documentation/ai_acknowledgment.md` and add any further material assistance and team verification.

## Final deliverables
Completed and tested static, dynamic and API collection evidence; immutable raw and team-cleaned Ethiopian listing data; database schema and demonstrated retrieval queries; executed `notebooks/analysis_report.ipynb` with external merge/statistics/3+ visualizations; `reports/Executive_Summary.pdf`; requirements, source audit, data dictionary, cleaning report, contribution log and AI log.

Never invent listings, prices, source URLs, collection counts or findings. Avoid unnecessary personal data. Preserve provenance. Asking prices are not sale prices. Report missingness, source bias, match rates and limitations. Current tests cover only starter application logic, not rubric completion.
