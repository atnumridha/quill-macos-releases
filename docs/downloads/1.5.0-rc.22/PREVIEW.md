**Developer preview for Apple silicon Macs running macOS 13 or later.** This build is ad hoc signed. It lacks Developer ID authentication and Apple notarization. macOS may block it. Keep security protections enabled and test with copies of your files.

- Search full keys and values in JSON Viewer. Copy a name, value or path and expand just one branch.
- Use XML Tools to copy the path at the caret or show identity attributes in the status bar. Configure character conversion and indentation under Options.
- Pretty print XML across tabs with the optional Apply to all open files setting. This setting persists across launches. Review selections first. Indent-only formatting can change text whitespace.
- Switch Find tabs with Control+Tab and clear saved search history from a tab’s context menu.
- Open files in tabs and use + to add a tab in the same window.

The native XML implementation matched 128 formatting outputs and 5,572 path outputs from the original XML Tools 3.1.1.13 QuickXml engine on the tested inputs. These comparisons cover 16 formatting examples and 21 path examples.

The app passed nine live Mac interaction suites. The resource audit checked 956 static controls across 70 dialog templates and compared 226 icon groups and two bookmark images with the supplied Notepad++ 8.9.9.1 executable. Windows behavior and pixel comparisons remain pending.

Download **Quill-1.5.0-rc.22-macOS-arm64-local.zip** for the app. The corresponding GPLv3 application source is **Quill-1.5.0-rc.22-source.zip**. GitHub's automatic source archives contain the public website repository.

Quill is an independent native Swift editor. Original Notepad++ DLLs cannot run in it. Command routing and dialog metadata checks do not establish complete Windows parity. Saved macros can contain entered text. See the included privacy notes and compatibility reports.

[Project page and screenshots](https://atnumridha.github.io/quill-macos-releases/)
