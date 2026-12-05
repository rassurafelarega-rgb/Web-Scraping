# Proposed data dictionary

These are canonical target fields, not a claim that every source provides them. Record each source's raw field names and mapping decisions.

| Field | Type | Meaning / rule |
|---|---|---|
| source_name | string | Listing provider; provenance |
| source_url | URL | Original listing URL; required |
| source_listing_id | string | Provider ID; nullable; deduplicate with source |
| collected_at | datetime | Collection time and timezone |
| make / model | string | Preserve source values and normalized values |
| year | integer | Confirm whether source means manufacture/model year |
| price_etb | decimal | Preserve original amount/currency and conversion evidence |
| mileage_km | integer | Normalize to kilometres; preserve raw unit/value |
| fuel_type / transmission | category | Normalize only with documented mapping |
| condition_label | category | Source-stated condition; never infer |
| location | string | Normalize only with defensible mapping |
| listing_date | date | Nullable if not supplied |
| listing_completeness | decimal | Populated agreed fields / total agreed fields × 100 |
| vehicle_age_years | integer | Reference year minus manufacture year, only if reliable |
| annual_mileage_km | decimal | Mileage / positive vehicle age, only with reliable inputs |

For every source document raw field, canonical field, transformation, null behavior and manual validation evidence.
