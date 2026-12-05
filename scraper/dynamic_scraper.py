"""Single-page Selenium collector for an approved JS-rendered source.

No CAPTCHA, login, anti-bot or access-control bypass is attempted. A timeout
or access-denied response is recorded as a failure, not worked around.
"""
import argparse, csv, json, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def collect(config_path: Path, output_dir: Path):
    cfg=json.loads(config_path.read_text(encoding="utf-8"))
    url=cfg["source_url"]
    host=urlparse(url).netloc
    if not cfg.get("terms_approved",False):
        raise PermissionError("Terms approval is not documented. Collection stopped.")
    if host not in cfg.get("approved_hosts",[]):
        raise PermissionError(f"Host {host} is not on the approved host allowlist.")
    agent=cfg.get("user_agent","E-CAR-INTEL-Student-Research/1.0")
    rp=RobotFileParser(cfg.get("robots_url",f"{urlparse(url).scheme}://{host}/robots.txt"))
    rp.read()
    if not rp.can_fetch(agent,url):
        raise PermissionError("robots.txt disallows this URL for the configured user-agent.")
    options=webdriver.ChromeOptions()
    if cfg.get("headless",True):
        options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1440,1000")
    options.add_argument(f"--user-agent={agent}")
    driver=webdriver.Chrome(options=options)
    output_dir.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now(timezone.utc).isoformat()
    try:
        driver.set_page_load_timeout(35)
        driver.get(url)
        if any(term in driver.page_source.lower() for term in ("captcha","access denied","verify you are human")):
            raise PermissionError("Access-control or CAPTCHA page detected; stopped without bypass.")
        selector=cfg["card_selector"]
        try:
            WebDriverWait(driver,int(cfg.get("wait_seconds",20))).until(
                EC.presence_of_element_located((By.CSS_SELECTOR,selector)))
        except TimeoutException as exc:
            raise RuntimeError(f"Timed out waiting for listing selector {selector!r}; no records saved.") from exc
        cards=driver.find_elements(By.CSS_SELECTOR,selector)
        rows=[]
        for card in cards[:int(cfg.get("max_cards",50))]:
            row={"source_name":cfg["source_name"],"source_url":url,"collected_at_utc":stamp}
            for field,css in cfg.get("field_selectors",{}).items():
                found=card.find_elements(By.CSS_SELECTOR,css)
                row[field]=found[0].text.strip() if found else ""
            links=card.find_elements(By.CSS_SELECTOR,cfg.get("link_selector","a[href]"))
            row["listing_url"]=links[0].get_attribute("href") if links else ""
            rows.append(row)
        if not rows:
            raise RuntimeError("No listing records found; no dataset written.")
        (output_dir/"dynamic_rendered_page.html").write_text(driver.page_source,encoding="utf-8")
        with (output_dir/"dynamic_listings.csv").open("w",newline="",encoding="utf-8-sig") as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
        (output_dir/"dynamic_run_manifest.json").write_text(json.dumps({
            "source":url,"retrieved_at_utc":stamp,"records":len(rows),
            "page_title":driver.title,"status":"completed"},indent=2),encoding="utf-8")
        time.sleep(max(2.0,float(cfg.get("delay_seconds",3))))
        print(f"Extracted {len(rows)} records from one rendered page.")
        return len(rows)
    except (TimeoutException,WebDriverException) as exc:
        (output_dir/"dynamic_failure.txt").write_text(
            f"{type(exc).__name__}: {exc}\nNo access-control bypass attempted.\n",encoding="utf-8")
        raise
    finally:
        driver.quit()


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--config",type=Path,default=Path("configs/dynamic_source.example.json"))
    p.add_argument("--output",type=Path,default=Path("data/dynamic"))
    a=p.parse_args()
    collect(a.config,a.output)
