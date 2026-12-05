# Documented API method branch — six-source evaluation

This branch is the isolated implementation and testing track for **officially documented or explicitly authorized APIs**. It must investigate all six E-CAR INTEL sources.

## Six sources in scope

| Source ID | Marketplace | Listing URL | Current API evidence |
|---|---|---|---|
| afromekina | AfroMekina | https://afromekina.com/cars | No official public listing API verified |
| adey_market | Adey Market | https://adey-market.com/categories/cars | No official public listing API verified |
| jiji_ethiopia | Jiji Ethiopia | https://jiji.com.et/cars | No official public listing API verified; terms consent restrictions apply |
| ethiodrive | EthioDrive | https://ethiodrive.com/ | No official public listing API verified |
| cargebeya | CarGebeya | https://www.cargebeya.com/buy-cars | No official public listing API verified |
| ethiocar | Ethiocar | https://ethiocar.net/ | No official public listing API verified |

A `no_public_api_found` result is a valid finding. Do not invent endpoints, scrape undocumented private XHR calls, or treat a browser-internal endpoint as a public API.

## Existing supplementary reference sample

The branch may retain the previously documented six-make NHTSA vPIC reference sample. It is supplementary vehicle-reference data only. It is not an API for any Ethiopian marketplace, contains no Ethiopian asking-price listings, and must not be counted as scraped Ethiopian marketplace records.

## Current verified result (2026-12-05)

- No official public vehicle-listing API was verified for any of the six sources.
- No authorized API request was executed for Ethiopian marketplace listings.
- The supplementary NHTSA sample is not marketplace listing data.
- Ethiopian listing records collected through an API: **0**.

## Rules

- Read each source config in `configs/sources/` and `configs/source_method_matrix.json`.
- Check only official developer documentation, help pages or written authorization.
- Record API documentation URL, endpoint, method, parameters, pagination, response schema, rate limits and license/permission.
- Never reverse-engineer private endpoints or bypass access restrictions.
- Do not collect seller personal contact data.
- Save permitted raw responses under `data/raw/<source_id>/documented_api/`.
- Keep any non-marketplace external reference data under `data/external/` and clearly label it supplemental.

## Required branch deliverables

1. API documentation/permission investigation for all six sources.
2. Machine-readable `no_public_api_found` or authorized endpoint status per source.
3. Contract tests for documented response schemas and pagination.
4. Exact record counts, source provenance and limitations.
5. A clear separation between marketplace listings and supplemental reference datasets.

**Status:** no Ethiopian marketplace listing API integration is currently verified.
