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
        if int(meta["bundleBuild"]) >= 37:
            require(meta.get("xmlFormatterComparison") and meta.get("pluginResourceAudit"), "XML and plugin audits")
            for name in ("PluginControls.plist", "PluginLabels.plist"):
                require(source.read("Quill/"+name) == app.read(prefix+"Resources/"+name), name)
            for name in ("Tests/xml_format_cases.py", "XMLPath.swift", "XMLOptions.swift", "Viewer.swift"):
                require(source.getinfo("Quill/"+name).file_size > 0, name)
            evidence = (folder / "Plugin-verification.txt").read_text()
            require("128/128 XML formatter outputs match QuickXml" in evidence, "XML formatting report")
            require("5572/5572 XML path outputs match QuickXml" in evidence, "XML path report")
        if int(meta["bundleBuild"]) >= 38:
            require(meta.get("xmlToolbarComparison"), "XML toolbar reference comparison")
            for name in ("XMLAnnotations.swift", "PluginToolbar.swift", "Plugins/XMLWorker.swift"):
                require(source.getinfo("Quill/"+name).file_size > 0, name)
            raw = source.read("Quill/XMLToolbar.plist")
            require(raw == app.read(prefix+"Resources/XMLToolbar.plist"), "XML toolbar metadata")
            buttons = plistlib.loads(raw)
            require(len(buttons) == len({b["key"] for b in buttons}) == 19, "XML toolbar buttons")
            images = {f"bitmap-{b['bitmap']}.bmp" for b in buttons}
            images.update(f"icon_group-{b[mode]}.ico" for mode in ("light", "dark") for b in buttons)
            require(len(images) == 57, "XML toolbar artwork count")
            for name in images:
                path = "Toolbar/XMLTools/" + name
                require(source.read("Quill/"+path) == app.read(prefix+"Resources/"+path), path)
            controls = plistlib.loads(source.read("Quill/PluginControls.plist"))["dialog_2003"]
            require([(c["id"], c["role"]) for c in controls] == [(1, "button"), (2010, "textarea")],
                    "XML information dialog")
            require("inline annotations, dialog, alert and navigation" in evidence, "XML diagnostic report")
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
