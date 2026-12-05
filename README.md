# E-CAR INTEL

An Ethiopian multi-source used-car comparison and recommendation portal using web scraping and data analytics.

Course: Web Technologies and Web Scraping (DaSc4142), Debre Berhan University. Team capstone: maximum five members.

## Status
This repository is a foundation scaffold. No listing data has been collected, no source is approved for automated collection, and no analytical findings are claimed. The portal is not production-ready.

## Teacher rubric — 30 marks

| Area | Marks | Evidence |
|---|---:|---|
| Static, dynamic and API scraping plus responsible resilience | 8 | Approved collection methods, API, pagination/interaction, rate limits, backoff and logs |
| Cleaning and feature engineering | 6 | Audited transformations and at least two validated derived features |
| Database and retrieval | 5 | MySQL/MongoDB, keys, parameterized queries and aggregations |
| External merge and Data Science | 6 | Defensible join, match-rate validation, database-backed analysis and 3+ visualizations |
| Best practices and reporting | 5 | Reproducibility, source audit, notebook, executive brief, contribution and AI logs |

The team checklist targets 300–500 genuine usable records. This is a target, not a claim of collected data.

## Source approval gate
Check current Terms of Service, robots.txt, privacy implications and technical restrictions; obtain written permission where needed; record evidence and teacher approval in documentation/source_audit.md. Prior planning flagged AfroMekina as promising but permission unconfirmed; Jiji Ethiopia for user-content/privacy concerns; and Adey Market for a reported bulk-collection restriction. Re-check current terms; these are not legal determinations. Do not automate collection until approved. If blocked, stop and document; never bypass CAPTCHA, authentication or rate limits.

## Architecture
Approved static HTML + approved JS-rendered interface + approved public API -> immutable raw extracts/logs -> team-authored cleaning/features -> MySQL -> validated external dataset merge -> analysis notebook and Flask portal -> technical report and executive brief.

## Layout
- app/: Flask portal foundation, templates and services
- scraper/: student-owned collector interfaces and TODOs
- database/: MySQL starter schema and query examples
- data/: raw, external and processed data (git-ignored)
- notebooks/: analysis notebook
- documentation/: source audit, data dictionary, cleaning, contribution and AI logs
- reports/: executive-summary template
- tests/: starter application tests

## Windows PowerShell setup
1. Install Python 3.11+ and MySQL 8.x.
2. Clone: git clone https://github.com/rassurafelarega-rgb/Web-Scraping.git; cd Web-Scraping
3. Run: py -3.11 -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
4. Copy .env.example to .env and configure local MySQL credentials. Never commit .env.
5. Create schema with: Get-Content .\database\database_setup.sql | mysql -u root -p
6. Run: python run.py. Open http://127.0.0.1:5000. The portal shows an honest empty state until genuine records are loaded.

## Work order
1. Get teacher approval and audit static, dynamic and API sources; identify a defensible external dataset.
2. Build small source-specific prototypes and manually validate samples.
3. Preserve raw extracts, source URLs/IDs, timestamps and logs. Collect 300–500 genuine records only if feasible and authorized.
4. Team-authored cleaning and at least two defensible features; report before/after counts.
5. Complete MySQL loading, uniqueness, parameterized filters and aggregations.
6. Retrieve records from MySQL, merge with the external dataset using a justified key, report match rates and execute notebook.
7. Connect actual database records to search, detail, compare and explainable recommendations.
8. Complete reports, logs, clean setup test and individual technical walkthrough.

## Academic integrity and AI acknowledgment
The teacher permits AI for learning, debugging, syntax checking, brainstorming and refactoring existing student-authored work when disclosed. The teacher prohibits AI-generated end-to-end scraping, cleaning or database pipelines submitted as the team's own, fabricated data, AI-generated analysis represented as student analysis, and code team members cannot explain. This repository therefore provides interfaces, TODOs, templates, starter schema and portal foundation—not a finished scraping/cleaning/loading pipeline or fake dataset. Your team must write, test, explain and document the assessed source-specific logic.

Initial AI use (2026-12-04): ChatGPT assisted with repository scaffold, documentation, Flask foundation and starter schema. Team review, understanding and testing are required. Keep documentation/ai_acknowledgment.md current.

## Final deliverables
Completed scraper_pipeline.py or Scrapy project; genuine static/dynamic/API evidence; immutable raw and team-cleaned data; database_setup.sql and retrieval queries; executed notebooks/analysis_report.ipynb with external merge/statistics/3+ visualizations; reports/Executive_Summary.pdf; requirements.txt, .env.example, source audit, data dictionary, cleaning report, contribution log and AI log.

Never invent listings, prices, source URLs, collection counts or findings. Avoid unnecessary personal data. Preserve provenance. Asking prices are not sale prices. Report missingness, source bias, match rates and limitations. Current tests cover only scaffold logic, not rubric completion.
