#!/usr/bin/env python3
"""Read-only 4over Core API client (v1 / DirectConnect 3.0).

Keys come from env vars only: FOUROVER_PUBLIC_KEY, FOUROVER_PRIVATE_KEY.
FOUROVER_BASE defaults to https://api.4over.com (sandbox: https://sandbox-api.4over.com).

Auth (per api-users.4over.com page 44):
  signature = HMAC_SHA256(key = sha256_hex(private_key), msg = HTTP_METHOD)
  GET/DELETE  -> ?apikey=<public>&signature=<sig>
  POST/PUT/PATCH -> header  Authorization: API <public>:<sig>
The 2017 startup kit mentions an UPPERCASE signature string; probe() tries both.

This script never POSTs orders or files and never DELETEs anything.
Allowed POSTs are the read-style services only: /shippingquote, /addressvalidation,
/requirements/products.

Usage:
  python3 -I fourover.py probe
  python3 -I fourover.py get /printproducts/categories [max=500 offset=0 ...]
  python3 -I fourover.py dump <outdir>        # categories + products + baseprices (raw JSON)
"""
import hashlib, hmac, json, os, sys, time, urllib.parse, urllib.request, urllib.error

BASE = os.environ.get("FOUROVER_BASE", "https://api.4over.com").rstrip("/")
PUB = os.environ.get("FOUROVER_PUBLIC_KEY", "")
PRIV = os.environ.get("FOUROVER_PRIVATE_KEY", "")
SAFE_POSTS = {"/shippingquote", "/addressvalidation", "/requirements/products"}
UPPER = os.environ.get("FOUROVER_SIG_UPPER", "") == "1"


def sig(method):
    key = hashlib.sha256(PRIV.encode()).hexdigest().encode()
    s = hmac.new(key, method.upper().encode(), hashlib.sha256).hexdigest()
    return s.upper() if UPPER else s


def call(method, path, params=None, body=None, retries=3):
    method = method.upper()
    if method == "DELETE" or (method == "POST" and path not in SAFE_POSTS) or method in ("PUT", "PATCH"):
        raise SystemExit(f"refused: {method} {path} is not read-only")
    params = dict(params or {})
    headers = {"Accept": "application/json"}
    data = None
    if method == "GET":
        params.update(apikey=PUB, signature=sig("GET"))
    else:
        headers["Authorization"] = f"API {PUB}:{sig(method)}"
        headers["Content-Type"] = "application/json"
        data = json.dumps(body or {}).encode()
    qs = urllib.parse.urlencode(params, doseq=True)
    url = f"{BASE}{path}" + (f"?{qs}" if qs else "")
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read().decode("utf-8", "replace")
                try:
                    return r.status, json.loads(raw)
                except ValueError:
                    return r.status, raw
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", "replace")
            if e.code in (429, 502, 503, 504) and attempt < retries - 1:
                time.sleep(2 * (attempt + 1)); continue
            return e.code, raw[:2000]
        except urllib.error.URLError as e:
            if attempt < retries - 1:
                time.sleep(2 * (attempt + 1)); continue
            return 0, str(e)


def paged(path, params=None, page=500):
    """Walk max/offset pagination; yields entities."""
    off = 0
    while True:
        p = dict(params or {}); p.update(max=page, offset=off)
        st, js = call("GET", path, p)
        if st != 200 or not isinstance(js, dict):
            raise RuntimeError(f"{path} offset={off}: {st} {str(js)[:300]}")
        ents = js.get("entities") or []
        yield from ents
        if len(ents) < page:
            break
        off += page
        time.sleep(0.3)


def probe():
    global UPPER
    for upper in (False, True):
        UPPER = upper
        st, js = call("GET", "/organizations")
        print(f"signature {'UPPER' if upper else 'lower'} -> HTTP {st}")
        if st == 200:
            print(json.dumps(js, indent=1)[:1500])
            return
    print("auth failed both ways; check keys / base URL (sandbox vs production)")


def dump(outdir):
    os.makedirs(outdir, exist_ok=True)
    cats = list(paged("/printproducts/categories"))
    json.dump(cats, open(f"{outdir}/categories.json", "w"), indent=1)
    prods = list(paged("/printproducts/products"))
    json.dump(prods, open(f"{outdir}/products.json", "w"), indent=1)
    cat_map = {}
    for c in cats:
        cid = c.get("id") or c.get("category_uuid")
        cat_map[cid] = [p.get("product_uuid") for p in paged(f"/printproducts/categories/{cid}/products")]
        time.sleep(0.2)
    json.dump(cat_map, open(f"{outdir}/category_products.json", "w"), indent=1)
    print(f"{len(cats)} categories, {len(prods)} products -> {outdir}")


if __name__ == "__main__":
    if not (PUB and PRIV):
        raise SystemExit("set FOUROVER_PUBLIC_KEY and FOUROVER_PRIVATE_KEY")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "probe"
    if cmd == "probe":
        probe()
    elif cmd == "get":
        kv = dict(a.split("=", 1) for a in sys.argv[3:])
        st, js = call("GET", sys.argv[2], kv)
        print(st); print(json.dumps(js, indent=1) if not isinstance(js, str) else js)
    elif cmd == "dump":
        dump(sys.argv[2])
    else:
        raise SystemExit(__doc__)
