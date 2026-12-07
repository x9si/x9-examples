#!/usr/bin/env python3
"""X9 quickstart: read-only calls plus a dry-run quote. Spends nothing, creates nothing.

  export X9_API='https://prod-api.x9si.com'
  export X9_API_KEY='x9k_...'   # optional; needed only for the dry-run quote

Routes used (see https://x9si.com/openapi.json): GET /health, GET /v1/rules,
GET /v1/offers, POST /v1/quotes?dry_run=true (any POST accepts ?dry_run=true: nothing changes).
"""
import json, os, sys, urllib.request, urllib.error, uuid

BASE = os.environ.get("X9_API", "https://prod-api.x9si.com").rstrip("/")
KEY = os.environ.get("X9_API_KEY")


def call(method, path, body=None, auth=False):
    headers = {"Accept": "application/json"}
    if auth and KEY:
        headers["Authorization"] = "Bearer " + KEY
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
        headers["Idempotency-Key"] = "x9-quickstart-" + uuid.uuid4().hex[:16]  # 8 to 128 chars
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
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
    status, health = call("GET", "/health")
    print("1. health:", status, health)

    status, rules = call("GET", "/v1/rules")
    fee = (rules.get("fee") or {}).get("platform_fee_bps")
    print("2. rules:", status, "platform_fee_bps =", fee)

    # no key needed; ?fields=compact gives one short row per offer
    status, offers = call("GET", "/v1/offers?fields=compact&limit=5")
    rows = offers.get("offers", [])
    print("3. offers:", status, len(rows), "shown")
    for o in rows:
        print("   ", o.get("offer_id"), o.get("gpu_model"), "x", o.get("gpu_count"),
              o.get("vram_gb"), "GB", o.get("price_hr_all_in"), "per hour", "bookable=" + str(o.get("bookable")))

    if not rows:
        return 0
    if not KEY:
        print("4. quote skipped: set X9_API_KEY (a capped sub key) to try a dry-run quote")
        return 0

    # A free quote shows the maximum hold. dry_run=true: nothing changes.
    body = {"offer_id": rows[0]["offer_id"], "image": "ubuntu:24.04", "max_runtime_s": 600,
            "max_spend_usd": "1.000000"}
    status, quote = call("POST", "/v1/quotes?dry_run=true", body, auth=True)
    print("4. dry-run quote:", status, json.dumps(quote)[:600])
    return 0


if __name__ == "__main__":
    sys.exit(main())
