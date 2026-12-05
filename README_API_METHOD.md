# API collection branch — target API status and supplementary reference data

## Intended marketplace scope
The project's three intended listing sources are:
1. AfroMekina — https://www.afromekina.com/
2. Adey Market — https://adey-market.com/categories/cars
3. Jiji Ethiopia — https://jiji.com.et/am/addis-ababa/cars

No official public API or authorized data feed has been verified for any of these three marketplaces. Do not call an undocumented internal endpoint an official API, and do not use the API method to bypass a site's terms or access controls.

## Existing supplementary sample
The branch retains a limited NHTSA vPIC vehicle-reference sample. It is not scraped Ethiopian marketplace data, does not contain local asking prices or seller listings, and cannot be counted as the project's target-source collection.

The public NHTSA vPIC endpoint GetMakesForVehicleType/car?format=json returned 195 passenger-car makes in prior research. Six make rows (Toyota, Hyundai, BYD, Suzuki, Nissan and Kia) were saved as a reference sample. The endpoint is US-oriented and its coverage depends on manufacturer submissions.

## Difficulty and limitations
- Official target-source API integration: not currently possible to verify. No documented API credentials, endpoints, usage terms or response schema were established for AfroMekina, Adey Market or Jiji.
- NHTSA reference API: low basic access difficulty; medium integration difficulty. It is documented and does not require registration, but uses automated traffic rate control.
- Direct outbound HTTPS from the isolated execution container previously failed DNS resolution. Therefore a full local automated API run/model-level output was not verified.
- Jiji's terms prohibit copying, modifying or distributing another user's content without the respective user's consent and prohibit harvesting user personal information without consent. No Jiji API or collection permission is established.

## Outcome
Official API for AfroMekina: not verified.
Official API for Adey Market: not verified.
Official API for Jiji Ethiopia: not verified.
NHTSA reference API sample: 6 make rows retained; supplementary only.
Ethiopian listing records collected through an API: 0.
Status: pending an official API/data-feed offer from one of the target marketplaces or instructor-approved external dataset plan.

## Academic and technical note
An API criterion should be satisfied with a documented, permitted API relevant to the project and transparently described. Do not represent NHTSA as an API supplied by the three Ethiopian sources. Do not invent API endpoints or fabricate records.
