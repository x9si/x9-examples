#!/usr/bin/env python3
"""X9 quickstart: keyless, read-only calls. Spends nothing, creates nothing.

  export X9_API='https://prod-api.x9si.com'
  python3 examples/quickstart.py

Routes used (see https://x9si.com/openapi.json): GET /health, GET /v1/rules,
GET /v1/offers. The MCP tools fit_model, search_offers and get_market_price
also need no key.
"""
import os
import sys
import json
import urllib.request
import urllib.error

BASE = os.environ.get("X9_API", "https://prod-api.x9si.com").rstrip("/")


def call(path):
    headers = {"Accept": "application/json"}
    req = urllib.request.Request(BASE + path, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        raw = e.read().decode()
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, {"raw": raw[:300]}


def main():
    status, _health = call("/health")
    print("1. GET /health:", status)

    status, _rules = call("/v1/rules")
    print("2. GET /v1/rules:", status)

    status, offers = call("/v1/offers?fields=compact&limit=5")
    count = len(offers.get("offers", [])) if isinstance(offers, dict) else 0
    print("3. GET /v1/offers:", status, "rows_returned=", count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
