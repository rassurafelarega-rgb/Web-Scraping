"""Collect public vehicle make/model reference data from NHTSA vPIC.

Supplementary manufacturer reference data, NOT Ethiopian classified listings.
The API documents public access and traffic rate control.
"""
from __future__ import annotations
import argparse, csv, json, time
from datetime import datetime, timezone
from pathlib import Path
import requests

BASE = "https://vpic.nhtsa.dot.gov/api/vehicles"
USER_AGENT = "E-CAR-INTEL-Student-Research/1.0 (academic vehicle reference dataset)"
RELEVANT = {"TOYOTA","HYUNDAI","BYD","SUZUKI","NISSAN","KIA","MERCEDES-BENZ","VOLKSWAGEN","HONDA","MITSUBISHI"}

def get_json(session, url):
    response = session.get(url, timeout=30)
    response.raise_for_status()
    payload = response.json()
    if "success" not in payload.get("Message", "").lower():
        raise RuntimeError(f"Unexpected API response: {payload.get('Message')}")
    return payload

def collect(output_dir: Path, include_models=True, delay=0.5):
    output_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept":"application/json"})
    url = f"{BASE}/GetMakesForVehicleType/car?format=json"
    payload = get_json(session, url)
    stamp = datetime.now(timezone.utc).isoformat()
    (output_dir/"vpic_car_makes_raw.json").write_text(
        json.dumps({"retrieved_at_utc":stamp,"endpoint":url,"response":payload},indent=2),
        encoding="utf-8")
    selected = [x for x in payload.get("Results",[]) if x.get("MakeName","").upper() in RELEVANT]
    rows=[]
    for make in selected:
        rows.append({"make_id":make.get("MakeId"),"make_name":make.get("MakeName"),
                     "vehicle_type_id":make.get("VehicleTypeId"),"vehicle_type_name":make.get("VehicleTypeName"),
                     "model_id":"","model_name":"","retrieved_at_utc":stamp,"api_source":url})
        if include_models:
            model_url=f"{BASE}/GetModelsForMakeId/{make['MakeId']}?format=json"
            try:
                models=get_json(session,model_url)
                (output_dir/f"vpic_models_{make['MakeId']}_raw.json").write_text(
                    json.dumps({"retrieved_at_utc":stamp,"endpoint":model_url,"response":models},indent=2),
                    encoding="utf-8")
                for item in models.get("Results",[]):
                    rows.append({"make_id":make.get("MakeId"),"make_name":make.get("MakeName"),
                                 "vehicle_type_id":make.get("VehicleTypeId"),"vehicle_type_name":make.get("VehicleTypeName"),
                                 "model_id":item.get("Model_ID"),"model_name":item.get("Model_Name"),
                                 "retrieved_at_utc":stamp,"api_source":model_url})
            except requests.RequestException as exc:
                print(f"WARNING model lookup failed for {make.get('MakeName')}: {exc}")
            time.sleep(max(0.5,delay))
    fields=["make_id","make_name","vehicle_type_id","vehicle_type_name","model_id","model_name","retrieved_at_utc","api_source"]
    with (output_dir/"vpic_ethiopia_relevant_reference.csv").open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader(); writer.writerows(rows)
    print(f"API makes returned={len(payload.get('Results',[]))}; selected={len(selected)}; rows={len(rows)}")
    return len(rows)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=Path("data/api"))
    p.add_argument("--makes-only",action="store_true")
    p.add_argument("--delay",type=float,default=0.5)
    a=p.parse_args()
    collect(a.output,not a.makes_only,a.delay)
