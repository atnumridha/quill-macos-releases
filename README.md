# Quill for Mac

Quill is a native text and code editor for Apple silicon, built for people looking for a Notepad++ alternative on macOS. It includes tabs, search in files, syntax highlighting, split views, a document map, XML validation and a JSON query tree. Quill is an independent project.

[Visit the project page](https://atnumridha.github.io/quill-macos-releases/) or [download the 1.5.0-rc.19 source](docs/downloads/1.5.0-rc.19/Quill-1.5.0-rc.19-source.zip). The source package contains the Swift editor, native bundles, resources, build instructions and tests. The [Apple silicon developer preview](docs/downloads/1.5.0-rc.19/Quill-1.5.0-rc.19-macOS-arm64-local.zip) is an experimental build for local evaluation. Its ad hoc signature lacks Developer ID authentication and Apple notarization. macOS may block it. Use disposable files and read the privacy notes about local draft storage. Stable distribution remains pending.

[Verify downloads](docs/SHA256SUMS) · [Build information](docs/downloads/1.5.0-rc.19/build.json)

RC19 adds Shortcut Mapper, Plugins Admin, saved Run commands, digest windows and multi-document save prompts. It also fixes a case where editing after Save All left a file unmarked. [Read the guide for Notepad++ users on Mac](https://atnumridha.github.io/quill-macos-releases/notepad-plus-plus-for-mac.html). [Review the dialog audit](docs/downloads/1.5.0-rc.19/Quill-dialog-coverage.csv). Quill stores up to 16 recent queries locally. RemesPath assignments modify the active document. Review queries before submitting them. Read the [plugin test report](docs/downloads/1.5.0-rc.19/Plugin-verification.txt).

See [release notes](CHANGELOG.md), [command audit](docs/downloads/1.5.0-rc.19/Quill-command-coverage.csv), [privacy](PRIVACY.md), [security](SECURITY.md), [notices](NOTICE.md) and [GPLv3](LICENSE). The Windows plugin DLLs cannot be loaded by this app.

This repository hosts the public release page and source snapshots. GitHub's automatically generated repository archive contains the website. The versioned Quill source ZIP is the buildable application source.
