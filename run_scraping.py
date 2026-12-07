"""Run the 6-source x 3-method E-CAR INTEL scraping audit."""
import argparse, logging
from scraper.engine import run_all

def main():
    parser=argparse.ArgumentParser(description="Audit six Ethiopian car marketplaces using static, browser and documented API methods.")
    parser.add_argument("--collect",action="store_true",help="Persist records only when source configuration explicitly confirms terms, permission and robots access.")
    args=parser.parse_args()
    logging.basicConfig(level=logging.INFO,format="%(asctime)s | %(levelname)s | %(message)s")
    rows=run_all(diagnostic_only=not args.collect)
    print("\nE-CAR INTEL SCRAPING AUDIT\n"+"="*90)
    for r in rows:
        print(f"{r.get('source_name','?'):16} | {r.get('method','?'):16} | {r.get('status','?'):38} | candidates={r.get('candidate_count',0)} records={r.get('records',0)}")
    print("\nReports: reports/scraping_runs/")
    if not args.collect: print("Diagnostic mode: no listing records saved. Do not enable collection until permission is established.")

if __name__=="__main__": main()
