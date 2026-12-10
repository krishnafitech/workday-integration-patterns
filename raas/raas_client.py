"""Minimal Workday RaaS (Report as a Service) client in Python.

Pulls an advanced custom report that is enabled as a web service, as JSON,
and saves it as CSV. Useful for finance extracts: trial balance, journal
lines, worker lists, supplier invoices.

URL pattern (copy it from the report: Actions > Web Service > View URLs > JSON):
  https://<host>/ccx/service/customreport2/<tenant>/<report_owner>/<Report_Name>?format=json

Authentication here is Basic auth with an Integration System User (ISU).
OAuth is also possible and is preferred by many security teams. See README.

Environment variables (never hard-code credentials):
  WD_HOST, WD_TENANT, WD_REPORT_OWNER, WD_REPORT_NAME, WD_ISU_USER, WD_ISU_PASSWORD

Run:
  python raas_client.py --demo                     (offline, uses sample JSON)
  python raas_client.py --prompt Period=2026-06    (real tenant, report prompts as key=value)
"""
import argparse
import json
import os
import sys
import time
from urllib.parse import quote, urlencode

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))


def build_url(host, tenant, owner, report, prompts=None, fmt="json"):
    params = dict(prompts or {})
    params["format"] = fmt
    path = "/".join(quote(p, safe="") for p in (tenant, owner, report))
    return f"https://{host}/ccx/service/customreport2/{path}?{urlencode(params)}"


def fetch(url, user, password, retries=3, timeout=300):
    import requests
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(url, auth=(user, password), timeout=timeout)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (401, 403):
                raise SystemExit(f"Auth or permission error {r.status_code}. Check the ISU, its security "
                                 "group, domain access, and that the report is shared with the ISU.")
            print(f"Attempt {attempt}: HTTP {r.status_code}: {r.text[:200]}")
        except requests.RequestException as exc:
            print(f"Attempt {attempt}: {exc}")
        time.sleep(2 ** attempt)
    raise SystemExit("RaaS call failed after retries.")


def to_frame(payload):
    """RaaS JSON returns rows under the Report_Entry key."""
    rows = payload.get("Report_Entry", [])
    # flatten nested values (multi-instance fields come back as lists or dicts)
    return pd.json_normalize(rows, sep="_")


def basic_checks(df, key_cols=(), amount_col=None):
    print(f"Rows: {len(df)}. Columns: {list(df.columns)}")
    keys = [c for c in key_cols if c in df]
    for c in keys:
        print(f"Blank {c}: {df[c].isna().sum()}")
    if keys:
        print(f"Duplicate rows on {keys}: {df.duplicated(keys).sum()}")
    if amount_col and amount_col in df:
        df[amount_col] = pd.to_numeric(df[amount_col], errors="coerce")
        print(f"Total {amount_col}: {df[amount_col].sum():,.2f}. Non-numeric: {df[amount_col].isna().sum()}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--prompt", action="append", default=[], help="report prompt as Name=Value")
    ap.add_argument("--out", default=os.path.join(HERE, "outputs", "report.csv"))
    a = ap.parse_args()

    if a.demo:
        with open(os.path.join(HERE, "sample_report.json")) as f:
            payload = json.load(f)
        print("Demo URL:", build_url("wd2-impl-services1.workday.com", "mytenant", "ISU_Finance",
                                     "Trial_Balance_Extract", {"Period": "2026-06"}))
    else:
        need = ["WD_HOST", "WD_TENANT", "WD_REPORT_OWNER", "WD_REPORT_NAME", "WD_ISU_USER", "WD_ISU_PASSWORD"]
        missing = [k for k in need if not os.environ.get(k)]
        if missing:
            sys.exit(f"Set these environment variables first: {missing}. Or run with --demo.")
        prompts = dict(p.split("=", 1) for p in a.prompt)
        url = build_url(os.environ["WD_HOST"], os.environ["WD_TENANT"], os.environ["WD_REPORT_OWNER"],
                        os.environ["WD_REPORT_NAME"], prompts)
        payload = fetch(url, os.environ["WD_ISU_USER"], os.environ["WD_ISU_PASSWORD"])

    df = to_frame(payload)
    basic_checks(df, key_cols=["Company", "Ledger_Account"], amount_col="Ending_Balance")
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    df.to_csv(a.out, index=False)
    print("Saved", a.out)


if __name__ == "__main__":
    main()
