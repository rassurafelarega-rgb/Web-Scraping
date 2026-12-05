# API collection branch — NHTSA vPIC

## What was tested
The public NHTSA vPIC endpoint `GetMakesForVehicleType/car?format=json` was opened and returned structured JSON with 195 passenger-car makes. Six make records (Toyota, Hyundai, BYD, Suzuki, Nissan and Kia) were extracted into `data/api/vpic_car_makes_sample.csv`. IDs and names are direct values from the returned API payload.

## Difficulty and limitations
- **Difficulty: low for basic access; medium for useful integration.** The endpoint is documented and does not require registration. The API explicitly uses automated traffic rate control, so the collector spaces model requests and bounds request volume.
- This is a US government vehicle reference catalogue, not an Ethiopian marketplace. It has no Ethiopian asking prices, seller listings or local listing locations.
- Coverage depends on manufacturer submissions to the US catalog. Some Ethiopia-market models and trims may be absent or differently represented.
- The web research interface retrieved the makes endpoint, but direct outbound HTTPS from the isolated execution container failed DNS resolution. Therefore a full local automated run and model-level output were **not** run here.
- The committed six-row CSV is a verified reference sample, not the full 195-row response and not Ethiopian listing data.

## Run locally
```powershell
pip install requests
python scraper/api_collector.py
```
Raw JSON and a normalized CSV are saved under `data/api`. Use `--makes-only` to avoid model requests. Keep at least a 0.5-second delay and stop on errors or throttling.

## Sources
- API endpoint: https://vpic.nhtsa.dot.gov/api/vehicles/GetMakesForVehicleType/car?format=json
- API documentation: https://vpic.nhtsa.dot.gov/api/
- API overview: https://vpic.nhtsa.dot.gov/about/

## Outcome
**Endpoint accessibility:** confirmed by public API response.  
**Sample extraction:** completed (6 makes).  
**Full local automated run/model collection:** not verified in this environment.  
**E-CAR INTEL role:** supplementary make/model normalization only; not Ethiopian market evidence.
