#!/usr/bin/env python3
"""Block a commit if anything looks like a secret. Exit 1 with the hits."""
import os, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", ".."))
PATTERNS = [
    (r"sk_live_[0-9A-Za-z]{10,}", "Stripe live key"),
    (r"(?<![A-Za-z0-9_/-])sk-(ant-|proj-)?[A-Za-z0-9_-]{24,}", "API key"),
    (r"AKIA[0-9A-Z]{16}", "AWS key"),
    (r"ghp_[0-9A-Za-z]{30,}", "GitHub token"),
    (r"xox[abp]-[0-9A-Za-z-]{10,}", "Slack token"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "Private key"),
    (r"(?i)\b(password|passwd|pwd)\b\s*[:=]\s*[\x22\x27]?[^\s\x22\x27{}]{6,}", "Password value"),
    (r"\b[3-6]\d{3}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b", "Card-like number"),
    (r"(?i)\brouting\s*(no|number|#)?\s*[:=]?\s*\d{9}\b", "Routing number"),
]
def luhn(num):
    d = [int(c) for c in num if c.isdigit()]
    if len(d) != 16: return False
    t = 0
    for i, x in enumerate(reversed(d)):
        if i % 2: x = x * 2 - 9 if x > 4 else x * 2
        t += x
    return t % 10 == 0

hits = []
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x != ".git"]
    for fn in files:
        p = os.path.join(d, fn)
        if fn == "scan_secrets.py":
            continue
        try:
            text = open(p, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for rx, label in PATTERNS:
            for m in re.finditer(rx, text):
                if label == "Card-like number":
                    if not luhn(m.group(0)):
                        continue
                    # bare 16-digit runs (platform/object IDs) only count near a card keyword
                    if re.fullmatch(r"\d{16}", m.group(0)) and not re.search(r"(?i)card|visa|mastercard|amex|cc\b|pan\b|cvv|expir", text[max(0, m.start()-40):m.start()]):
                        continue
                line = text.count("\n", 0, m.start()) + 1
                hits.append(f"{os.path.relpath(p, ROOT)}:{line}: {label}")
if hits:
    print("Possible secrets, fix before committing:\n" + "\n".join(hits[:50]))
    sys.exit(1)
print("secret scan clean")
