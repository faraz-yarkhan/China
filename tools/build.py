#!/usr/bin/env python3
"""Build the shareable versions of the planner from index.html + data.js + map-data.js + app.js.

  python3 tools/build.py

Writes:
  china-trip-planner.html   single file with everything inlined (the one people download)
  .build/site/              copy for the claude.ai page (printing/downloads switched off there)

It also copies DATA_INFO.refreshed from data.js into the footer text of index.html, so the
date shows even where scripts don't run (iPhone file previews).
"""
import datetime
import hashlib
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

data = open("data.js", encoding="utf-8").read()
m = re.search(r'refreshed:\s*"(\d{4}-\d{2}-\d{2})"', data)
if not m:
    raise SystemExit("data.js: DATA_INFO.refreshed not found")
refreshed = datetime.date.fromisoformat(m.group(1))
label = f"{refreshed.day} {refreshed.strftime('%b %Y')}"
covers = re.search(r'covers:\s*"([^"]+)"', data).group(1)

page = open("index.html", encoding="utf-8").read()
page, n = re.subn(r'(<footer class="refresh" id="refreshFooter">)[^<]*(</footer>)',
                  rf"\g<1>Data last refreshed: {label} ({covers}). Checked weekly.\g<2>", page)
if n != 1:
    raise SystemExit("index.html: refresh footer not found")
open("index.html", "w", encoding="utf-8").write(page)

single = page.replace('<script src="guide-data.js"></script>\n', "")  # the personal guide file isn't part of the shareable build
for f in ["data.js", "map-data.js", "app.js"]:
    js = open(f, encoding="utf-8").read().replace("</script", "<\\/script")
    single = single.replace(f'<script src="{f}"></script>', "<script>\n" + js + "\n</script>")
open("china-trip-planner.html", "w", encoding="utf-8").write(single)

os.makedirs(".build/site", exist_ok=True)
# Build stamp: a browser that kept an older app.js in its cache would run old code against this page.
# app.js carries the stamp; the page checks it and, if it doesn't match, fetches fresh copies once and reloads.
build_id = hashlib.sha1("".join(open(f, encoding="utf-8").read() for f in ["data.js", "map-data.js", "app.js"]).encode("utf-8")).hexdigest()[:10]
stale_check = (
    '<script>(function () { var B = "%s"; if (window.APP_BUILD === B) return;\n'
    '  function banner() { try { var d = document.createElement("div"); d.setAttribute("role", "alert"); d.style.cssText = "position:fixed;left:0;right:0;top:0;z-index:9999;background:#B3302A;color:#fff;font:600 14px system-ui,sans-serif;padding:10px 14px;text-align:center"; d.textContent = "This planner was updated. Reload the page (hold Shift while reloading) to get the latest version \u2014 the PDF and print layout depend on it."; document.body.appendChild(d); } catch (e) { /* no page yet */ } }\n'
    '  var k = "planner-reload-" + B; try { if (window.sessionStorage.getItem(k)) { banner(); return; } window.sessionStorage.setItem(k, "1"); } catch (e) { banner(); return; }\n'
    '  try { Promise.all(["app.js", "data.js", "map-data.js"].map(function (u) { return fetch(u, { cache: "reload" }); })).then(function () { location.reload(); }, banner); } catch (e) { banner(); }\n'
    '})();</script>\n' % build_id)
site = page.replace('<script src="data.js"></script>', '<script>window.NO_PRINT = true;</script>\n<script src="data.js"></script>', 1)
site = site.replace('<script src="app.js"></script>\n', '<script src="app.js"></script>\n' + stale_check, 1)
if stale_check not in site:
    raise SystemExit("index.html: app.js script tag not found for the build stamp")
open(".build/site/index.html", "w", encoding="utf-8").write(site)
for f in ["data.js", "map-data.js"]:
    shutil.copy(f, os.path.join(".build/site", f))
open(".build/site/app.js", "w", encoding="utf-8").write('window.APP_BUILD = "%s";\n' % build_id + open("app.js", encoding="utf-8").read())

print(f"Built china-trip-planner.html and .build/site/ — data refreshed {label}")
