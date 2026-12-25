#!/usr/bin/env python3
"""Regenerate sitemap.xml. <lastmod> is each page's last git commit date.

Run from the repo root *after* committing content changes:
    python3 scripts/gen_sitemap.py
(Files with uncommitted changes fall back to today's date.)
"""
import datetime, pathlib, subprocess

BASE = "https://choreunlock.com"
ROOT = pathlib.Path(__file__).resolve().parent.parent

def lastmod(path):
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)],
                         cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", str(path)],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out if out and not dirty else datetime.date.today().isoformat()

# (url path, source file) — same order/URL set as before, plus /about/
pages = [("/", "index.html"), ("/about/", "about/index.html"),
         ("/reading/", "reading/index.html"), ("/screen-time/", "screen-time/index.html"),
         ("/allowance/", "allowance/index.html"), ("/auto-lock/", "auto-lock/index.html"),
         ("/chores-for-screen-time/", "chores-for-screen-time/index.html"),
         ("/chore-chart-alternative/", "chore-chart-alternative/index.html"),
         ("/vs/parental-control-apps/", "vs/parental-control-apps/index.html"),
         ("/books/", "books/index.html")]
books = sorted(p.parent.name for p in (ROOT / "books").glob("*/index.html"))
pages += [(f"/books/{b}/", f"books/{b}/index.html") for b in books]

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for url, src in pages:
    lines.append(f"  <url><loc>{BASE}{url}</loc><lastmod>{lastmod(src)}</lastmod></url>")
lines.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"wrote sitemap.xml with {len(pages)} URLs")
