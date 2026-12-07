"""Configurable E-CAR INTEL diagnostics and approved listing collection."""
from __future__ import annotations
import csv, json, logging, re, time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser
import requests
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
CONFIG_DIR=ROOT/"configs"/"sources"
RAW_DIR=ROOT/"data"/"raw"
REPORT_DIR=ROOT/"reports"/"scraping_runs"
USER_AGENT="ECarIntelResearchBot/1.0 (academic project; configure a contact email locally)"
TIMEOUT=25
DELAY_SECONDS=3
MAX_CANDIDATES=50
LOG=logging.getLogger("ecarintel.scraper")
SOURCES={"afromekina":"AfroMekina","adey_market":"Adey Market","jiji_ethiopia":"Jiji Ethiopia","ethiodrive":"EthioDrive","cargebeya":"CarGebeya","ethiocar":"Ethiocar"}
CAR_WORDS=re.compile(r"\b(car|cars|vehicle|vehicles|toyota|hyundai|suzuki|nissan|honda|bmw|mercedes|mitsubishi|kia|volkswagen|land cruiser|corolla|hilux|rav4|prado)\b",re.I)
PRICE_RE=re.compile(r"(?:ETB|Birr|ብር)\s*[\d,]+(?:\.\d+)?|[\d,]+(?:\.\d+)?\s*(?:ETB|Birr|ብር)",re.I)
YEAR_RE=re.compile(r"\b(?:19[8-9]\d|20[0-2]\d)\b")
KM_RE=re.compile(r"\b[\d,]+\s*(?:km|kms|kilometers)\b",re.I)
PERSONAL_RE=re.compile(r"(?:\+?\d[\d\s().-]{7,}\d)|[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")

def utc_now(): return datetime.now(timezone.utc).isoformat()
def safe_url(url):
    p=urlparse(url); return p.scheme=="https" and bool(p.netloc)

def load_sources():
    out={}
    for path in sorted(CONFIG_DIR.glob("*.json")):
        try:
            cfg=json.loads(path.read_text(encoding="utf-8")); out[cfg["source_id"]]=cfg
        except Exception as exc: LOG.error("Could not load %s: %s",path,exc)
    return out

def check_robots(url,session):
    p=urlparse(url); robots_url=f"{p.scheme}://{p.netloc}/robots.txt"; rp=RobotFileParser()
    try:
        response=session.get(robots_url,timeout=TIMEOUT,headers={"User-Agent":USER_AGENT})
        if response.status_code in (401,403): return f"robots_http_{response.status_code}",False
        if response.status_code==404: return "robots_not_found",None
        response.raise_for_status(); rp.parse(response.text.splitlines())
        allowed=rp.can_fetch(USER_AGENT,url)
        return ("robots_allowed" if allowed else "robots_disallow"),allowed
    except requests.RequestException as exc: return f"robots_unreachable:{type(exc).__name__}",None

def stop_reason(status,text=""):
    if status in (401,403,429): return f"http_{status}_stop"
    t=text.lower()
    if any(x in t for x in ("captcha","verify you are human","access denied","unusual traffic")): return "challenge_or_access_denial_stop"
    return None

def candidate_links(html,base_url):
    soup=BeautifulSoup(html,"html.parser"); found={}
    for a in soup.select("a[href]"):
        href=a.get("href","").strip()
        if not href or href.startswith(("javascript:","mailto:","tel:","#")): continue
        absolute=urljoin(base_url,href)
        if urlparse(absolute).netloc!=urlparse(base_url).netloc: continue
        node=a
        for _ in range(4):
            if node.parent: node=node.parent
            classes=" ".join(node.get("class",[]) or []).lower()
            if node.name in ("article","li") or any(k in classes for k in ("card","listing","item","product","vehicle")): break
        text=" ".join(node.stripped_strings)[:1600]
        if len(text)<18: text=" ".join(a.stripped_strings)
        if CAR_WORDS.search(text) and (PRICE_RE.search(text) or YEAR_RE.search(text) or "detail" in href.lower()):
            found[absolute]={"url":absolute,"text":text}
        if len(found)>=MAX_CANDIDATES: break
    return list(found.values())

def extract_fields(text):
    clean=re.sub(r"\s+"," ",text).strip()
    price=PRICE_RE.search(clean); year=YEAR_RE.search(clean); km=KM_RE.search(clean)
    return {"make":None,"model":None,"year":int(year.group()) if year else None,
            "asking_price_text":price.group() if price else None,
            "mileage_text":km.group() if km else None,
            "raw_listing_text":clean[:1600],"quality_flags":["needs_manual_field_mapping"]}

def authorization(cfg,robots_allowed):
    if not cfg.get("collection_enabled",False): return False,"collection_disabled_in_source_config"
    if not cfg.get("terms_reviewed",False): return False,"terms_not_reviewed"
    if not cfg.get("platform_permission_confirmed",False): return False,"platform_permission_not_confirmed"
    if cfg.get("content_owner_consent_required",False) and not cfg.get("content_owner_consent_confirmed",False):
        return False,"content_owner_consent_not_confirmed"
    if robots_allowed is not True: return False,"robots_not_confirmed_allowed"
    return True,"authorized_by_local_configuration"

def write_json(path,payload):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")

def build_records(cfg,method,html,page_url,authorized):
    candidates=candidate_links(html,page_url); records=[]
    if authorized:
        for item in candidates:
            safe_text=PERSONAL_RE.sub("[REDACTED]",item["text"])
            records.append({"source_id":cfg["source_id"],"source_name":cfg["source_name"],
              "source_listing_id":None,"source_url":item["url"],"collected_at_utc":utc_now(),
              "collection_method":method,**extract_fields(safe_text)})
    return len(candidates),records

def save_records(cfg,method,records):
    out=RAW_DIR/cfg["source_id"]/method/f"listings_{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}.json"
    write_json(out,records); return str(out.relative_to(ROOT))

def run_static(cfg,diagnostic_only=True):
    url=cfg["listing_url"]; session=requests.Session()
    result={"source_id":cfg["source_id"],"source_name":cfg["source_name"],"method":"static_html","tested_at_utc":utc_now(),"test_url":url}
    if not safe_url(url): return {**result,"status":"invalid_or_non_https_url","records":0}
    try:
        robots_status,robots_allowed=check_robots(url,session); result["robots_status"]=robots_status
        authorized,reason=authorization(cfg,robots_allowed); result["collection_authorization"]=reason
        response=session.get(url,timeout=TIMEOUT,headers={"User-Agent":USER_AGENT,"Accept":"text/html,application/xhtml+xml"},allow_redirects=True)
        result.update({"http_status":response.status_code,"final_url":response.url,"content_type":response.headers.get("Content-Type","")})
        stop=stop_reason(response.status_code,response.text[:6000])
        if stop: return {**result,"status":stop,"records":0}
        response.raise_for_status()
        if "text/html" not in response.headers.get("Content-Type","").lower(): return {**result,"status":"not_html_response","records":0}
        if robots_allowed is False: return {**result,"status":"robots_disallow","records":0}
        count,records=build_records(cfg,"static_html",response.text,response.url,authorized and not diagnostic_only)
        result.update({"status":"success_candidates_detected" if count else "page_loaded_no_candidates","candidate_count":count,"records":len(records),"collection_mode":"diagnostic_only" if diagnostic_only or not authorized else "authorized_collection"})
        if records: result["output_file"]=save_records(cfg,"static_html",records)
        return result
    except requests.RequestException as exc: return {**result,"status":"request_failed","error":f"{type(exc).__name__}: {exc}","records":0}
    finally: session.close()

def run_dynamic(cfg,diagnostic_only=True):
    url=cfg["listing_url"]; session=requests.Session()
    result={"source_id":cfg["source_id"],"source_name":cfg["source_name"],"method":"dynamic_browser","tested_at_utc":utc_now(),"test_url":url}
    try:
        robots_status,robots_allowed=check_robots(url,session); result["robots_status"]=robots_status
        authorized,reason=authorization(cfg,robots_allowed); result["collection_authorization"]=reason
        if robots_allowed is False: return {**result,"status":"robots_disallow","records":0}
        try: from playwright.sync_api import sync_playwright
        except ImportError: return {**result,"status":"playwright_not_installed","records":0,"install_hint":"python -m pip install playwright; python -m playwright install chromium"}
        with sync_playwright() as p:
            browser=p.chromium.launch(headless=True); page=browser.new_page(user_agent=USER_AGENT)
            response=page.goto(url,wait_until="domcontentloaded",timeout=45000); page.wait_for_timeout(2500)
            html=page.content(); status=response.status if response else None
            result.update({"http_status":status,"final_url":page.url,"page_title":page.title()})
            stop=stop_reason(status,html[:8000])
            if stop: browser.close(); return {**result,"status":stop,"records":0}
            if status and status>=400: browser.close(); return {**result,"status":f"http_{status}","records":0}
            count,records=build_records(cfg,"dynamic_browser",html,page.url,authorized and not diagnostic_only)
            browser.close()
            result.update({"status":"success_candidates_detected" if count else "page_loaded_no_candidates","candidate_count":count,"records":len(records),"collection_mode":"diagnostic_only" if diagnostic_only or not authorized else "authorized_collection"})
            if records: result["output_file"]=save_records(cfg,"dynamic_browser",records)
            return result
    except Exception as exc: return {**result,"status":"browser_test_failed","error":f"{type(exc).__name__}: {exc}","records":0}
    finally: session.close()

def run_api(cfg):
    api=cfg.get("api",{}); result={"source_id":cfg["source_id"],"source_name":cfg["source_name"],"method":"documented_api","tested_at_utc":utc_now(),"records":0}
    if not api.get("documented") or not api.get("authorized") or not api.get("endpoint"):
        return {**result,"status":"no_documented_authorized_api_configured","reason":"No documented and authorized API configured; private endpoints are never guessed."}
    endpoint=api["endpoint"]
    if not safe_url(endpoint): return {**result,"status":"invalid_api_url"}
    try:
        response=requests.get(endpoint,timeout=TIMEOUT,headers={"User-Agent":USER_AGENT,"Accept":"application/json"})
        result["http_status"]=response.status_code
        if response.status_code in (401,403,429): return {**result,"status":f"http_{response.status_code}_stop"}
        response.raise_for_status(); payload=response.json()
        return {**result,"status":"api_reachable_payload_received","payload_type":type(payload).__name__,"top_level_keys":list(payload)[:30] if isinstance(payload,dict) else [],"note":"Map and validate the documented response schema before saving records."}
    except Exception as exc: return {**result,"status":"api_request_failed","error":f"{type(exc).__name__}: {exc}"}

def run_all(diagnostic_only=True):
    results=[]; configs=load_sources()
    for source_id,name in SOURCES.items():
        cfg=configs.get(source_id)
        if not cfg:
            results.append({"source_id":source_id,"source_name":name,"method":"all","status":"missing_source_config","records":0}); continue
        LOG.info("Testing %s",name)
        results.append(run_static(cfg,diagnostic_only)); time.sleep(DELAY_SECONDS)
        results.append(run_dynamic(cfg,diagnostic_only)); results.append(run_api(cfg)); time.sleep(DELAY_SECONDS)
    REPORT_DIR.mkdir(parents=True,exist_ok=True); stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    jp=REPORT_DIR/f"scraping_audit_{stamp}.json"; cp=REPORT_DIR/f"scraping_audit_{stamp}.csv"
    write_json(jp,results); fields=sorted({k for row in results for k in row})
    with cp.open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
        for row in results: w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in row.items()})
    LOG.info("Reports: %s and %s",jp,cp)
    return results
