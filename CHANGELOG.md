# Quill changelog

## 1.5.0-rc.2 · Private release candidate

- Added the Backup preferences page using the 18 controls from installer dialog 6800.
- Added periodic session snapshots, simple and timestamped save backups, and recovery of unsaved tabs. Changed or missing files with pending edits reopen as detached drafts when Quill detects the conflict.
- Session XML now carries selection byte offsets, active tab, bookmarks and view properties. Quill flattens both views into one tab bar and supports local Mac paths. Fold positions use a Quill-specific attribute.
- Read [the privacy notes](PRIVACY.md) before using session recovery for sensitive files.

## 1.5.0-rc.1 · Private release candidate

- Replaced the basic settings alert with a category list. Nine preference categories use dialog coordinates recovered from Notepad++ 8.9.9.1. A separate editor font page retains the prior wrap and size controls.
- Added five toolbar styles, control states, tab orientation, multi-row layout, file-state icons, drag ordering, and tab close preferences.
- Added style preview, cancel and save, 23 bundled editor themes, custom keywords and file extensions.
- Added clickable fold and bookmark margins, paired delimiters, a completion list and function hints.
- Introduced an independent app icon, the io.github.atnumridha.quill bundle identifier, license and privacy notices, source packaging and preflight checks. Existing local.quill.texteditor preferences remain in their old domain.
- Includes Swift implementations of selected XML Tools, JSON Tools, JSON Viewer, MIME Tools, NppConverter and NppExport commands.

### Open release issues

The interface uses AppKit and TextKit. Full Windows behavior, the complete preference set, live differential tests, DLL compatibility and exact rendering have not been established. PowerShell, Internet Explorer, the Notepad++ updater and its proxy remain unavailable. No Intel build has been tested. The local development artifact has an ad hoc signature and no Apple notarization.
