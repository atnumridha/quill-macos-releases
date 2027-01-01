"""Check public preview links, search metadata and downloads without network access."""
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

from verify_release import require, verify

DOCS = Path(__file__).resolve().parent / "docs"
SITE = "https://atnumridha.github.io/quill-macos-releases/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.canonical = None
        self.screenshots = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            require(attrs["id"] not in self.ids, f"duplicate ID {attrs['id']}")
            self.ids.add(attrs["id"])
        if tag == "img":
            require("alt" in attrs, f"missing alt attribute on {attrs.get('src')}")
        if attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        if "data-image" in attrs:
            self.screenshots.append(attrs["data-image"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(urlparse(attrs[key]))


def main():
    pages = {p.name: Page(p) for p in DOCS.glob("*.html")}
    sitemap = ET.parse(DOCS / "sitemap.xml")
    urls = {node.text for node in sitemap.findall("./{*}url/{*}loc")}
    require("Sitemap: " + SITE + "sitemap.xml" in (DOCS / "robots.txt").read_text(), "sitemap location")
    for name, page in pages.items():
        expected = SITE + ("" if name == "index.html" else name)
        require(page.canonical == expected and expected in urls, f"canonical or sitemap for {name}")
        for link in page.links:
            if link.scheme:
                continue
            target = "index.html" if link.path == "./" else link.path or name
            require((DOCS / target).is_file(), f"{name} links to missing {target}")
            if link.fragment:
                require(target in pages and link.fragment in pages[target].ids, f"{target}#{link.fragment}")
    gallery = (DOCS / "gallery.js").read_text()
    for key in pages["index.html"].screenshots:
        require((DOCS / "images" / (key + ".png")).is_file(), f"gallery image {key}")
        require(re.search(r"^\s*" + re.escape(key) + r":\s*'[^']+", gallery, re.M), f"gallery description {key}")
    html = (DOCS / "index.html").read_text()
    block = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    require(block, "application metadata")
    app = json.loads(block.group(1))
    version = app["softwareVersion"]
    folder = DOCS / "downloads" / version
    require(app["url"] == SITE and app["@type"] == "SoftwareApplication", "application URL and type")
    for key in ("downloadUrl", "releaseNotes", "screenshot"):
        url = app[key]
        require(url.startswith(SITE) and (DOCS / url[len(SITE):]).is_file(), key)
        if key != "screenshot":
            require((DOCS / url[len(SITE):]).parent == folder, f"version for {key}")
    for suffix in ("macOS-arm64-local", "source"):
        path = f"downloads/{version}/Quill-{version}-{suffix}.zip"
        require(any(link.path == path for link in pages["index.html"].links), path)
    verify(folder)
    checksums = (DOCS / "SHA256SUMS").read_text().splitlines()
    for path in folder.iterdir():
        line = hashlib.sha256(path.read_bytes()).hexdigest() + "  " + str(path.relative_to(DOCS))
        require(checksums.count(line) == 1, f"site checksum for {path.name}")
    print(f"Verified {len(pages)} pages, sitemap, gallery, release metadata and download links.")


if __name__ == "__main__":
    main()
