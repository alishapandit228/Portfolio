"""Export the public portfolio for review without running its backend."""
from pathlib import Path
import json
import os
from scripts.verify_preview import build_manifest, MANIFEST
from urllib.parse import urlsplit
from datetime import date
import re
import shutil

from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from backend.main import app
from backend.content import P, posts

out = Path("preview-output")
out.mkdir(exist_ok=False)
public = Path("frontend/public")
for folder in ("art", "enhanced", "media"):
    if (public / folder).exists():
        shutil.copytree(public / folder, out / folder)
for script in ("theme.js", "site.js", "redesign.js"):
    shutil.copyfile(public / script, out / script)
css = (public / "site.css").read_text().replace("url(/art/", "url(art/")
(out / "site.css").write_text(css)

paths = ["/", "/blog", "/status"]
paths += ["/projects/" + p["slug"] for p in P["projects"]]
paths += ["/blog/" + p["slug"] for p in posts()]
pages = {p: p.strip("/").replace("/", "-") + ".html" for p in paths}
pages["/"] = "index.html"

with TestClient(app) as client:
    for path, filename in pages.items():
        response = client.get(path)
        response.raise_for_status()
        page = BeautifulSoup(response.text, "html.parser")
        for node in page.select("[href], [src]"):
            for attr in ("href", "src"):
                url = node.get(attr, "")
                if not url.startswith("/"):
                    continue
                target = urlsplit(url)
                location = P["resume"].removeprefix("/assets/") if target.path in ("/resume", "/resume/download") else pages.get(target.path, target.path.removeprefix("/assets/").lstrip("/"))
                node[attr] = location + ("#" + target.fragment if target.fragment else "")
        form = page.select_one("#contact-form")
        if form:
            for control in form.select("button,input,textarea"):
                control["disabled"] = ""
            form.select_one("[role=status]").string = "Email delivery is disabled in this preview."
        stats = page.select_one("#github-stats")
        if stats:
            del stats["id"]
            link = page.new_tag("a", href=P["github"])
            link.string = "View current activity on GitHub"
            stats.clear()
            stats.append(link)
        if path == "/status":
            detail = page.select_one(".reading")
            for item in detail.select("p"):
                item.decompose()
            note = page.new_tag("p")
            note.string = "Interactive preview. The production API is offline here."
            detail.append(note)
        # A no-index static preview has no authoritative production origin.
        # Do not publish TestClient's http://testserver metadata or let CDN HTTPS
        # rewriting alter those invalid canonical tags after integrity hashing.
        for metadata in page.select('link[rel="canonical"], meta[property="og:url"], meta[property="og:image"], meta[property="og:image:alt"], meta[name="twitter:card"], script[type="application/ld+json"]'):
            metadata.decompose()
        robots = page.new_tag("meta", attrs={"name":"robots", "content":"noindex,nofollow"})
        page.head.append(robots)
        (out / filename).write_text(str(page))

# Bind every exported byte to the source revision before publishing.
(out / MANIFEST).write_text(json.dumps(build_manifest(out, os.getenv("GITHUB_SHA", "local")), indent=2) + "\n")
