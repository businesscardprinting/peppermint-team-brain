#!/usr/bin/env python3
"""Read-only Print.com API client for Print Peppermint (no order placement by design).

Usage:
  export PRINTCOM_API_KEY=...
  python3 printcom.py products
  python3 printcom.py product luxurious-businesscards
  python3 printcom.py price luxurious-businesscards '{"copies":100,"material":"600gr_gmund_cotton_max_white",...}'
  python3 printcom.py ship luxurious-businesscards '{...options...}' DE 10783
  python3 printcom.py countries
  python3 printcom.py orders
"""
import json, os, sys, urllib.request, urllib.error

BASE = os.environ.get("PRINTCOM_BASE", "https://api.print.com")
KEY = os.environ.get("PRINTCOM_API_KEY")


def call(method, path, body=None, lang="en-EN"):
    if not KEY:
        sys.exit("Set PRINTCOM_API_KEY")
    if method not in ("GET", "POST"):
        sys.exit("read-only client")
    if method == "POST" and not any(path.startswith(p) for p in ("/products/", "/shipping/")):
        sys.exit("POST allowed only for price/shipping calculations")
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(body).encode() if body is not None else None,
        method=method,
        headers={"Authorization": "PrintApiKey " + KEY, "Content-Type": "application/json", "Accept-Language": lang},
    )
    try:
        return json.loads(urllib.request.urlopen(req, timeout=60).read())
    except urllib.error.HTTPError as e:
        return {"http_error": e.code, "body": e.read().decode()[:1000]}


def fill_required(sku, opts):
    """Fill required, unlocked properties with the first option that doesn't hit an exclude group."""
    prod = call("GET", f"/products/{sku}?view=reseller")
    opts = dict(opts)

    def excluded(o):
        for grp in prod.get("excludes", []):
            if all(str(o.get(c["property"])) in [str(x) for x in c["options"]] for c in grp):
                return True
        return False

    for p in prod.get("properties", []):
        s = p["slug"]
        if s in opts or p.get("locked") or not p.get("required"):
            continue
        for o in p["options"]:
            opts[s] = o["slug"]
            if not excluded(opts):
                break
    return opts


def main(a):
    cmd = a[0] if a else "products"
    if cmd == "products":
        out = call("GET", "/products")
    elif cmd == "product":
        out = call("GET", f"/products/{a[1]}?view=reseller")
    elif cmd == "price":
        opts = fill_required(a[1], json.loads(a[2]))
        out = call("POST", f"/products/{a[1]}/price", {"sku": a[1], "options": opts, "deliveryPromise": 0})
    elif cmd == "ship":
        opts = fill_required(a[1], json.loads(a[2]))
        addr = {"firstName": "Test", "lastName": "Client", "fullstreet": "Street 1", "city": "City",
                "postcode": a[4], "country": a[3], "telephone": "[phone removed]"}
        out = call("POST", "/shipping/shipping-possibilities", {
            "item": {"sku": a[1], "options": opts, "deliveryPromise": 0,
                     "shipments": [{"address": addr, "copies": opts["copies"], "price": 0}]},
            "address": {"country": a[3], "postcode": a[4]}, "numberOfDays": 10})
    elif cmd == "countries":
        out = call("GET", "/shipping/shippable-countries")
    elif cmd == "orders":
        out = call("GET", "/orders?page=1&pagesize=50")
    else:
        sys.exit(__doc__)
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
