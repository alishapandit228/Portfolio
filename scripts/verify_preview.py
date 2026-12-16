"""Verify a published static preview against the exact locally built release."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import time
from urllib.parse import quote, urljoin, urlsplit
from urllib.request import Request, urlopen

MANIFEST = "preview-manifest.json"
HERO = "I build software that solves real-world problems."
REQUIRED = {
    "index.html", "site.css", "site.js", "redesign.js", "theme.js",
    "art/alisha-pandit.webp", "art/ap-monogram.svg", "art/ui.svg", "media/resume.pdf",
    "projects-deployhub.html", "projects-labquest.html",
    "projects-ai-resume-analyser.html", "projects-arogya-caller.html",
}


def preview_url(repository, commit):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError("Expected an owner/repository name")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Preview URLs must use the full immutable commit SHA")
    return f"https://raw.githack.com/{repository}/{commit}/index.html"


def build_manifest(root, source_revision):
    root = Path(root)
    files = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and not path.is_symlink() and path.name != MANIFEST:
            body = path.read_bytes()
            files[path.relative_to(root).as_posix()] = {
                "sha256": hashlib.sha256(body).hexdigest(), "bytes": len(body)
            }
    return {"source_revision": source_revision, "files": files}


def fetch(url):
    request = Request(url, headers={
        "User-Agent": "Alisha-Pandit-preview-verifier",
        "Accept-Encoding": "identity",
    })
    with urlopen(request, timeout=25) as response:
        if response.status != 200:
            raise AssertionError(f"Unexpected HTTP {response.status}: {url}")
        return response.read()


def check_file(path, body, expected):
    actual = {"sha256": hashlib.sha256(body).hexdigest(), "bytes": len(body)}
    if actual != expected:
        raise AssertionError(f"Published file differs from this build: {path}")


def verify_release(url, expected, download=fetch):
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.hostname != "raw.githack.com":
        raise ValueError("Expected the HTTPS raw.githack.com preview URL")
    segments = parts.path.strip("/").split("/")
    if len(segments) != 4 or not re.fullmatch(r"[0-9a-f]{40}", segments[2]):
        raise ValueError("A mutable branch URL cannot identify a verified release")
    if segments[3] != "index.html" or parts.query or parts.fragment:
        raise ValueError("Expected the exact immutable index.html URL")
    base = url.rsplit("/", 1)[0] + "/"
    published = json.loads(download(urljoin(base, MANIFEST)))
    if published != expected:
        raise AssertionError("Published manifest does not match this source revision/build")
    if not REQUIRED.issubset(expected["files"]):
        raise AssertionError("The release is missing required redesign assets/pages")

    def verify(entry):
        path, digest = entry
        if path.startswith("/") or ".." in path.split("/") or "\\" in path:
            raise ValueError("Unsafe manifest path")
        check_file(path, download(urljoin(base, quote(path, safe="/-._~"))), digest)

    with ThreadPoolExecutor(max_workers=8) as executor:
        list(executor.map(verify, expected["files"].items()))
    print(f"Verified source {expected['source_revision']} and all {len(expected['files'])} published files")
    return base


def diagnose_alias(url, expected_index):
    """Record the mutable CDN alias for diagnosis; never use it as release identity."""
    try:
        request = Request(url, headers={"Accept-Encoding": "identity"})
        with urlopen(request, timeout=20) as response:
            headers = {name: response.headers.get(name) for name in (
                "Age", "Cache-Control", "ETag", "Last-Modified", "X-Cache", "CF-Cache-Status"
            ) if response.headers.get(name)}
            body = response.read()
        current = hashlib.sha256(body).hexdigest() == expected_index["sha256"]
        print("Mutable branch alias diagnostics:", json.dumps({
            "url": url, "matches_this_build": current, "cache_headers": headers
        }))
        return current
    except Exception as error:
        print(f"Mutable branch alias diagnostic unavailable: {type(error).__name__}: {error}")
        return None


def navigate(page, url):
    page.goto(url, wait_until="networkidle", timeout=60000)
    # The host may require its standard third-party-content disclosure once.
    # Use the actual consent button; do not seed cookies or skip content checks.
    if page.title().strip() == "External Content Notice | rawgit.hack":
        notice = page.get_by_role("button", name="Open the page", exact=True)
        if notice.count() != 1:
            raise AssertionError("Unexpected CDN disclosure page")
        notice.click()
        page.wait_for_load_state("networkidle")
        print("Accepted the CDN's standard external-content disclosure", flush=True)


def check_export_metadata(root):
    for filename in Path(root).glob("*.html"):
        if "http://testserver" in filename.read_text():
            raise AssertionError(f"Invalid test-server metadata in export: {filename.name}")


def verify_browser(url, local_root):
    from bs4 import BeautifulSoup
    from playwright.sync_api import sync_playwright, expect

    local_root = Path(local_root)
    base = url.rsplit("/", 1)[0] + "/"
    errors, failures = [], []
    output = Path("preview-verification")
    output.mkdir(exist_ok=True)
    with sync_playwright() as runner:
        browser = runner.chromium.launch(channel="chromium")
        context = browser.new_context(viewport={"width": 1440, "height": 1000}, reduced_motion="reduce")
        page = context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        context.on("response", lambda response: failures.append((response.status, response.url))
                   if response.status >= 400 else None)
        navigate(page, url)
        expect(page.get_by_role("heading", name=HERO, exact=True)).to_be_visible()
        expect(page.locator('use[href="art/ui.svg#cloud"]')).to_have_count(0)
        expect(page.locator('.brand use')).to_have_attribute("href", "art/ui.svg#ap")
        page.locator("#theme").select_option("night")
        expect(page.locator("body")).to_have_css("background-color", "rgb(17, 18, 24)")
        portrait = page.get_by_role("img", name="Alisha Pandit", exact=True)
        expect(portrait).to_have_attribute("src", "art/alisha-pandit.webp")
        assert portrait.evaluate("image => image.complete && image.naturalWidth > 0")
        page.screenshot(path=str(output / "desktop.png"), animations="disabled")

        page.locator('[data-project-open="deployhub"]').click()
        expect(page.locator("#project-deployhub")).to_be_visible()
        page.keyboard.press("Escape")
        expect(page.locator("#project-deployhub")).not_to_be_visible()
        page.locator(".project-link").first.click()
        expect(page.get_by_role("heading", name="DeployHub", exact=True)).to_be_visible()
        for filename in sorted(local_root.glob("projects-*.html")):
            title = BeautifulSoup(filename.read_text(), "html.parser").select_one("h1").get_text(" ", strip=True)
            navigate(page, urljoin(base, filename.name))
            expect(page.get_by_role("heading", name=title, exact=True)).to_be_visible()

        navigate(page, url)
        with page.expect_popup() as popup:
            page.locator('.actions a[href="media/resume.pdf#view=Fit"]').click()
        resume = popup.value
        resume.wait_for_load_state("networkidle")
        expect(resume).to_have_url(urljoin(base, "media/resume.pdf#view=Fit"))
        expect(resume.locator("iframe")).to_have_count(0)
        viewer=next((frame for frame in resume.frames if frame.url.startswith('chrome-extension://')),None)
        if viewer is None:
            viewer=resume.wait_for_event('framenavigated',predicate=lambda frame:frame.url.startswith('chrome-extension://'))
        expect(viewer.locator('pdf-viewer')).to_be_visible()
        pdf = resume.request.get(urljoin(base, "media/resume.pdf"))
        assert pdf.ok and pdf.headers["content-type"].startswith("application/pdf")
        assert pdf.body() == (local_root / "media/resume.pdf").read_bytes()
        assert pdf.body().startswith(b"%PDF-")
        resume.close()

        phone = browser.new_page(viewport={"width": 390, "height": 844},
                                 is_mobile=True, has_touch=True, reduced_motion="reduce")
        phone.on("pageerror", lambda error: errors.append(str(error)))
        navigate(phone, url)
        expect(phone.get_by_role("heading", name=HERO, exact=True)).to_be_visible()
        assert phone.evaluate("document.documentElement.scrollWidth <= innerWidth")
        phone.locator("#menu-toggle").click()
        phone.locator('#portfolio-nav a[data-section="projects"]').click()
        expect(phone.locator("#projects")).to_be_in_viewport()
        phone.goto(url, wait_until="networkidle")
        phone.screenshot(path=str(output / "mobile.png"), animations="disabled")
        assert not failures, failures
        assert not errors, errors
        browser.close()
    print("Browser verification passed: new hero, portrait, theme/CSS, JS dialog/menu, four project pages, resume and mobile")


def diagnose_release(url, local_root):
    """Compare CDN variants with origin bytes without accepting modified content."""
    base = url.rsplit("/", 1)[0] + "/"
    local_root = Path(local_root)
    for host in ("raw.githack.com", "rawcdn.githack.com", "raw.githubusercontent.com"):
        for name in ("blog.html", "index.html", "site.css"):
            target = urljoin(base.replace("raw.githack.com", host), name)
            try:
                request = Request(target, headers={"User-Agent": "Alisha-Pandit-preview-verifier",
                                                   "Accept-Encoding": "identity"})
                with urlopen(request, timeout=15) as response:
                    body = response.read()
                    headers = {key: response.headers.get(key) for key in (
                        "Content-Type", "Content-Encoding", "Age", "Cache-Control",
                        "X-Githack-Cache-Status", "CF-Cache-Status"
                    ) if response.headers.get(key)}
                expected = (local_root / name).read_bytes()
                offset = next((index for index, pair in enumerate(zip(expected, body))
                               if pair[0] != pair[1]), min(len(expected), len(body)))
                print("CDN byte diagnostic:", json.dumps({
                    "url": target, "matches": expected == body, "headers": headers,
                    "expected_bytes": len(expected), "actual_bytes": len(body),
                    "first_difference": offset,
                    "expected_excerpt": expected[max(0, offset-40):offset+200].decode("utf-8", "replace"),
                    "actual_excerpt": body[max(0, offset-40):offset+200].decode("utf-8", "replace")
                }), flush=True)
            except Exception as error:
                print(f"CDN byte diagnostic failed for {target}: {type(error).__name__}: {error}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--directory", type=Path, default=Path("preview-output"))
    parser.add_argument("--branch-url")
    arguments = parser.parse_args()
    check_export_metadata(arguments.directory)
    expected = json.loads((arguments.directory / MANIFEST).read_text())
    if expected["source_revision"] != arguments.source:
        raise AssertionError("Local export does not belong to the requested source revision")
    if arguments.branch_url:
        diagnose_alias(arguments.branch_url, expected["files"]["index.html"])
    for attempt in range(1, 7):
        try:
            verify_release(arguments.url, expected)
            verify_browser(arguments.url, arguments.directory)
            break
        except Exception as error:
            print(f"Release verification attempt {attempt}/6 failed: {type(error).__name__}: {error}", flush=True)
            if attempt == 1:
                diagnose_release(arguments.url, arguments.directory)
            if attempt == 6:
                raise
            time.sleep(10)
    print("VERIFIED_PREVIEW_URL=" + arguments.url)
    result = {"source_revision": arguments.source, "url": arguments.url,
              "verified_files": len(expected["files"]), "browser_verified": True}
    Path("preview-verification").mkdir(exist_ok=True)
    Path("preview-verification/result.json").write_text(json.dumps(result, indent=2) + "\n")
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
            summary.write("## Verified portfolio preview\n\n[" + arguments.url + "](" + arguments.url + ")\n\n")
            summary.write("Source: " + arguments.source + "\n\n")
            summary.write(f"All {len(expected['files'])} exported files matched SHA-256 hashes; desktop/mobile browser checks passed.\n")


if __name__ == "__main__":
    main()
