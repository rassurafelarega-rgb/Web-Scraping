"""One-page static HTML collector with explicit permission and robots gates.

Configure selectors only after manually inspecting an approved source. This
module intentionally does not guess site markup or crawl pagination.
"""
import argparse, csv, hashlib, json, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser
import requests
from bs4 import BeautifulSoup


def collect(config_path: Path, output_dir: Path):
    cfg=json.loads(config_path.read_text(encoding="utf-8"))
    url=cfg["source_url"]
    host=urlparse(url).netloc
    if not cfg.get("terms_approved",False):
        raise PermissionError("Terms approval is not documented. Collection stopped.")
    if host not in cfg.get("approved_hosts",[]):
        raise PermissionError(f"Host {host} is not on the approved host allowlist.")
    agent=cfg.get("user_agent","E-CAR-INTEL-Student-Research/1.0")
    robots_url=cfg.get("robots_url",f"{urlparse(url).scheme}://{host}/robots.txt")
    rp=RobotFileParser(robots_url)
    rp.read()
    if not rp.can_fetch(agent,url):
        raise PermissionError(f"robots.txt disallows this URL for {agent}.")
    session=requests.Session()
    session.headers.update({"User-Agent":agent,"Accept":"text/html"})
    response=session.get(url,timeout=25)
    response.raise_for_status()
    output_dir.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now(timezone.utc).isoformat()
    raw_path=output_dir/f"static_raw_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.html"
    raw_path.write_bytes(response.content)
    soup=BeautifulSoup(response.text,"html.parser")
    card_selector=cfg["card_selector"]
    cards=soup.select(card_selector)
    rows=[]
    for card in cards:
        row={"source_name":cfg["source_name"],"source_url":url,"collected_at_utc":stamp,
             "raw_sha256":hashlib.sha256(response.content).hexdigest()}
        for field,selector in cfg.get("field_selectors",{}).items():
            node=card.select_one(selector)
            row[field]=node.get_text(" ",strip=True) if node else ""
        link=card.select_one(cfg.get("link_selector","a[href]"))
        row["listing_url"]=requests.compat.urljoin(url,link.get("href")) if link else ""
        rows.append(row)
    if not rows:
        raise RuntimeError(f"No listing cards matched {card_selector!r}; inspect markup manually.")
    csv_path=output_dir/"static_listings.csv"
    with csv_path.open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    (output_dir/"static_run_manifest.json").write_text(json.dumps({
        "source":url,"status":response.status_code,"retrieved_at_utc":stamp,
        "cards_extracted":len(rows),"raw_file":raw_path.name,"csv_file":csv_path.name,
        "robots_url":robots_url,"terms_approved":True},indent=2),encoding="utf-8")
    time.sleep(max(2.0,float(cfg.get("delay_seconds",2))))
    print(f"Extracted {len(rows)} records from one approved page.")
    return len(rows)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--config",type=Path,default=Path("configs/static_source.example.json"))
    p.add_argument("--output",type=Path,default=Path("data/static"))
    a=p.parse_args()
    collect(a.config,a.output)
