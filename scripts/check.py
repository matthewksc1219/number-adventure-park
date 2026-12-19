#!/usr/bin/env python3
"""Validate index.html: size, no external assets, no embedded secrets."""
import re, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "index.html"
html = p.read_text(encoding="utf-8")
errors = []
if len(html) < 50000:
    errors.append("index.html unexpectedly small")
ext = re.findall(r'(?:src|href)\s*=\s*"https?://[^"]+"', html)
if ext:
    errors.append(f"external assets found: {ext[:5]}")
if re.search(r'sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}', html):
    errors.append("possible embedded secret")
for token in ["奇幻數字探險樂園", "Number Adventure Park"]:
    if token not in html:
        errors.append(f"missing title token: {token}")
if errors:
    print("FAIL:", "; ".join(errors)); sys.exit(1)
print(f"OK: index.html {len(html)} chars, no external assets, no embedded secrets")
