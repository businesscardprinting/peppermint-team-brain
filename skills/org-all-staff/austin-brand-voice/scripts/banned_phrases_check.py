#!/usr/bin/env python3
"""
banned_phrases_check.py — scan a draft for off-brand phrasing in Austin / Print Peppermint copy.

Usage:
    python3 banned_phrases_check.py path/to/draft.md

Exit code 0 = clean, 1 = issues found. Case-insensitive, reports line numbers.
This is a guardrail, not a judge — a hit is a prompt to look, not an automatic rewrite.
"""

import re
import sys

# Absolute, everywhere. Slurs / ableist terms. Any hit fails hard.
HARD_STOP = [
    r"\bretarded\b",
    r"\bretard\b",
]

# Generic premium-print clichés (the template trap).
CLICHES = [
    r"\belevate your\b",
    r"\blasting impression\b",
    r"\bstand out from the (crowd|competition)\b",
    r"\bquality you can (trust|count on)\b",
    r"\bwhere quality meets affordability\b",
    r"\bone-?stop shop\b",
    r"\ball your (printing )?needs\b",
    r"\bbring your vision to life\b",
    r"\bsecond to none\b",
    r"\bunparalleled\b",
    r"\bunrivaled\b",
    r"\bcutting-?edge\b",
    r"\bstate-of-the-art\b",
    r"\bnext-?level\b",
    r"\bluxury redefined\b",
    r"\bredefining\b",
]

# AI / hype tells.
AI_TELLS = [
    r"\bin today'?s fast-paced world\b",
    r"\bin the world of\b",
    r"\blook no further\b",
    r"\bunlock\b",
    r"\bseamless\b",
    r"\bgame-?changer\b",
    r"\bdelve\b",
    r"\btestament to\b",
    r"\bembark on a journey\b",
    r"\bnestled\b",
    r"\belevate\b",
]


# Offshore-template / VA-English tells (added v1.2) — instantly break the Austin voice.
OFFSHORE_TELLS = [
    r"\bhope this (email|message) finds you well\b",
    r"\bkindly (do the needful|revert|advise|confirm)\b",
    r"\bgreetings of the day\b",
    r"\bdear valued customer\b",
    r"\bas per your (request|requirement)\b",
    r"\bplease be informed\b",
    r"\bthank you for your kind\b",
    r"\bawaiting your (kind )?response\b",
]

GROUPS = [
    ("HARD STOP (slur — never, anywhere)", HARD_STOP, True),
    ("Generic premium-print cliché", CLICHES, False),
    ("AI / hype tell", AI_TELLS, False),
    ("Offshore-template tell (v1.2)", OFFSHORE_TELLS, False),
]


def scan(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    hard_hit = False
    total = 0

    for label, patterns, is_hard in GROUPS:
        group_hits = []
        for i, line in enumerate(lines, 1):
            for pat in patterns:
                for m in re.finditer(pat, line, flags=re.IGNORECASE):
                    group_hits.append((i, m.group(0), line.strip()))
        if group_hits:
            print(f"\n[{label}] — {len(group_hits)} hit(s)")
            for ln, frag, context in group_hits:
                print(f"  line {ln}: \"{frag}\"  →  {context[:90]}")
            total += len(group_hits)
            if is_hard:
                hard_hit = True

    print("\n" + "=" * 60)
    if total == 0:
        print("Clean. No banned phrasing found.")
        return 0
    if hard_hit:
        print(f"{total} issue(s). A HARD STOP was triggered — fix before anything else.")
    else:
        print(f"{total} issue(s). Review each against the Proofing-Table Test and rewrite.")
    return 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 banned_phrases_check.py path/to/draft.md")
        sys.exit(2)
    sys.exit(scan(sys.argv[1]))
