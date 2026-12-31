# Quill for Mac

Quill is a native text and code editor for Apple silicon, built for people looking for a Notepad++ alternative on macOS. It includes tabs, search in files, syntax highlighting, split views, a document map, XML validation and a JSON query tree. Quill is an independent project.

[Visit the project page](https://atnumridha.github.io/quill-macos-releases/) or [download the 1.5.0-rc.17 source](docs/downloads/1.5.0-rc.17/Quill-1.5.0-rc.17-source.zip). The source package contains the Swift editor, native bundles, resources, build instructions and tests. The [Apple silicon developer preview](docs/downloads/1.5.0-rc.17/Quill-1.5.0-rc.17-macOS-arm64-local.zip) is an experimental build for local evaluation. Its ad hoc signature lacks Developer ID authentication and Apple notarization. macOS may block it. Use disposable files and read the privacy notes about local draft storage. Stable distribution remains pending.

[Verify downloads](docs/SHA256SUMS) · [Build information](docs/downloads/1.5.0-rc.17/build.json)

RC17 adds a Ctrl-Tab document switcher, tab previews, customizable context menus, matching XML tags and JSON imports from files and HTTP APIs. Quill stores up to 16 recent queries locally. RemesPath assignments modify the active document. Review queries before submitting them. Read the [plugin test report](docs/downloads/1.5.0-rc.17/Plugin-verification.txt).

See [release notes](CHANGELOG.md), [command audit](docs/downloads/1.5.0-rc.17/Quill-command-coverage.csv), [privacy](PRIVACY.md), [security](SECURITY.md), [notices](NOTICE.md) and [GPLv3](LICENSE). The Windows plugin DLLs cannot be loaded by this app.

This repository hosts the public release page and source snapshots. GitHub's automatically generated repository archive contains the website. The versioned Quill source ZIP is the buildable application source.
