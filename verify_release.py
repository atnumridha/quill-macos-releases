"""Check a Quill preview directory without launching the application or extracting files."""
import argparse
import hashlib
import json
from pathlib import Path
import plistlib
import zipfile


def require(ok, detail):
    if not ok:
        raise SystemExit("Release check failed: " + detail)


def verify(folder):
    meta = json.loads((folder / "build.json").read_bytes())
    version = meta["version"]
    require(folder.name == version, "version directory")
    require(meta["architecture"] == "arm64" and meta["license"] == "GPL-3.0-only", "release metadata")
    app_name = f"Quill-{version}-macOS-arm64-local.zip"
    source_name = f"Quill-{version}-source.zip"
    notices = {"LICENSE", "NOTICE.md", "PRIVACY.md", "NotepadPlusPlus-LICENSE.txt",
               "JSONTools-LICENSE.txt", "JSONViewer-LICENSE.txt"}
    expected = notices | {app_name, source_name, "CHANGELOG.md", "build.json", "PREVIEW.md",
                          "Quill-tests.txt", "Plugin-verification.txt", "Quill-command-coverage.csv",
                          "Quill-dialog-coverage.csv"}
    manifest = (folder / "SHA256SUMS").read_text().splitlines()
    actual = [hashlib.sha256((folder / name).read_bytes()).hexdigest() + "  " + name for name in expected]
    require(sorted(actual) == sorted(manifest), "missing, unexpected or changed checksummed files")
    with zipfile.ZipFile(folder / app_name) as app, zipfile.ZipFile(folder / source_name) as source:
        for archive in (app, source):
            require(archive.testzip() is None, "archive integrity")
            require(len(archive.namelist()) == len(set(archive.namelist())), "duplicate archive entry")
        prefix = "Quill.app/Contents/"
        info = plistlib.loads(app.read(prefix + "Info.plist"))
        require(info["QuillVersion"] == version == source.read("Quill/VERSION").decode().strip(), "version")
        require(info["CFBundleVersion"] == meta["bundleBuild"], "bundle build")
        require(info["LSMinimumSystemVersion"] == meta["minimumMacOS"], "macOS requirement")
        require(source.comment.decode() == meta["commit"], "source commit")
        require(app.getinfo(prefix + "MacOS/Quill").file_size > 0, "application executable")
        for name in ("build.py", "main.swift", "Packaging/package.py", "Checks.swift"):
            require(source.getinfo("Quill/" + name).file_size > 0, name)
        for name in notices:
            require(source.read("Quill/" + name) == app.read(prefix + "Resources/" + name)
                    == (folder / name).read_bytes(), name)
        require(source.read("Quill/CHANGELOG.md") == (folder / "CHANGELOG.md").read_bytes(), "changelog")
        icons = [p for p in source.namelist() if p.startswith("Quill/Toolbar/") and p.endswith((".ico", ".rgba"))]
        require(bool(icons), "missing icon resources")
        for path in icons:
            require(source.read(path) == app.read(prefix + "Resources/" + path[6:]), path)
    print(f"Verified {version} build {meta['bundleBuild']} with {len(actual)} checksums, "
          f"{len(notices)} notices and {len(icons)} source and bundle icon files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    verify(parser.parse_args().folder)
