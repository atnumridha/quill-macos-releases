# Quill for Mac

Quill is a native text and code editor for Apple silicon, built for people looking for a Notepad++ alternative on macOS. It includes tabs, search in files, syntax highlighting, split views, a document map, XML validation and a JSON query tree. Quill is an independent project.

[Visit the project page](https://atnumridha.github.io/quill-macos-releases/) or [download the 1.5.0-rc.23 source](docs/downloads/1.5.0-rc.23/Quill-1.5.0-rc.23-source.zip). The source package contains the Swift editor, native bundles, resources, build instructions and tests. The [Apple silicon developer preview](docs/downloads/1.5.0-rc.23/Quill-1.5.0-rc.23-macOS-arm64-local.zip) is an experimental build for local evaluation. Its ad hoc signature lacks Developer ID authentication and Apple notarization. macOS may block it. Use disposable files and read the privacy notes about local draft storage. Stable distribution remains pending.

[Verify downloads](docs/SHA256SUMS) · [Build information](docs/downloads/1.5.0-rc.23/build.json)

RC23 adds inline XML diagnostics, configurable XML toolbar buttons, a JSON Viewer shortcut and a Show Symbol menu on the toolbar. [Read the guide for Notepad++ users on Mac](https://atnumridha.github.io/quill-macos-releases/notepad-plus-plus-for-mac.html). [Review the dialog audit](docs/downloads/1.5.0-rc.23/Quill-dialog-coverage.csv). Quill stores up to 16 recent queries locally. RemesPath assignments modify the active document. Review queries before submitting them. Read the [plugin test report](docs/downloads/1.5.0-rc.23/Plugin-verification.txt).

See [release notes](CHANGELOG.md), [command audit](docs/downloads/1.5.0-rc.23/Quill-command-coverage.csv), [privacy](PRIVACY.md), [security](SECURITY.md), [notices](NOTICE.md) and [GPLv3](LICENSE). The Windows plugin DLLs cannot be loaded by this app.

This repository hosts the public release page and source snapshots. GitHub's automatically generated repository archive contains the website. The versioned Quill source ZIP is the buildable application source.

## Verify the preview

From a checkout of this public repository, run `python3 verify_release.py docs/downloads/1.5.0-rc.23`. The script reads both ZIP files without launching Quill. It checks the file hashes, app and source versions, source commit recorded in the ZIP, licenses, notices and icon data. Starting with build 37 it also compares plugin controls and labels between the two archives and checks for the XML comparison reports. It cannot authenticate a publisher or establish that the binary was compiled from the supplied source.

Build 38 also checks the XML toolbar metadata, all 57 XML button images, the Information dialog and the diagnostic test report. Run `python3 -B verify_site.py` from the repository root to check the current preview, local links, gallery, sitemap, structured data and site checksums together.

The GPLv3 license applies to the editor. The project may offer paid builds and support in the future. The preview requires no subscription.
