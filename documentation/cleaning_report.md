# Cleaning and feature-engineering report

**Status: NOT STARTED.** Fill from the team's raw extracts and executed transformations. Never invent before/after counts.

## Provenance
- Raw file(s):
- Approved source(s):
- Collection dates:
- Initial row count:
- Fields and types:

## Quality assessment
| Check | Before | Action / rationale | After | Validation evidence |
|---|---:|---|---:|---|
| Exact duplicates | TBD | TBD | TBD | TBD |
| Key duplicates | TBD | TBD | TBD | TBD |
| Missing price/year/mileage | TBD | TBD | TBD | TBD |
| Invalid values | TBD | TBD | TBD | TBD |
| Currency and unit inconsistencies | TBD | TBD | TBD | TBD |

Document raw value, transformation, assumptions, null handling and manually checked examples. Never overwrite raw files.

## Candidate features
- Vehicle age = reference year − manufacture year, only if reliable.
- Annual mileage = odometer km / vehicle age, only if age is positive.
- Listing completeness = populated agreed fields / total agreed fields × 100.

Do not calculate when inputs are missing or invalid. Explain excluded rows and edge cases. Discuss source coverage, missingness, duplicates, asking-price caveats, time mismatch, location ambiguity and sampling bias.
