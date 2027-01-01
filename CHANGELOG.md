# Quill changelog

## 1.5.0-rc.23 · Development candidate

- XML Tools now shows syntax and schema errors inline. Choose Dialog or Alert in Options for a separate report. Navigate errors in the active tab and clear them with Escape or an edit.

- Show All Characters now offers the compact symbol menu from its arrow and the full Show Symbol menu on right-click.

- Added the JSON Viewer toolbar shortcut and 19 XML Tools buttons with the original standard, light and dark artwork. Use XML Tools → Options → Toolbar to choose buttons. Quill also reads toolbarButtonsConf.xml at startup.

## 1.5.0-rc.22 · Development candidate

- The two Current XML Path commands now copy paths. XML Tools shows the live path in the status bar and includes options for identity attributes, node positions, XML character conversions, validation limits and formatting.

- XML Tools now detects XML declarations, formats with each tab’s indentation settings and offers indent-only formatting and an optional Apply to all open files mode. Selection conversions keep their results selected. The About dialog identifies the original project.

- JSON Viewer now searches full keys and values, displays paths such as JSON.items[0].name, and supports copying individual fields and expanding or collapsing one branch. The dock uses the original button artwork and supports Control-scroll zoom and double-click reset. The About panel includes upstream credits.

- Find in Projects now requires a selected, open panel. Closing a panel removes it from the search and replacement targets.

- Added five rectangular Find dialog tabs with Control+Tab navigation. The dialog remembers its location, width, compact layout and search settings. Incremental search now counts matches by default.
- Added local history for searches, replacements, file filters and directories. Right-click a search tab to clear history or disable retention between launches.

## 1.5.0-rc.21 · Development candidate

- Matched the editor’s separate line number, bookmark, change history and fold margins to the upstream widths. Added visible-line sizing, saved-line markers, tree connectors, recursive fold gestures and the original bookmark artwork.

- Restored Notepad++ close, pin and monitoring artwork in the tab bar. Inactive tabs highlight on hover, split panes show distinct focus stripes, and pinning a background tab updates the strip without switching files.

- Added macOS file associations, previous-app restoration and a session warning with per-server choices for mounted network files.

- Restored the editor layout after Post-It, Full Screen and Distraction Free Mode. Added the separate restore button, adjustable margins, Document Map keyboard scrolling and dock close gestures.
- Preserved folder hierarchy when importing project directories. Added the project path editor, keyboard commands and panel-specific Find in Projects.

- Added the user-defined language editor, UDL 2.1 XML import and export, custom syntax rules and folding.
- Added Multi-Instance & Date preferences, launch flags, dedicated session saving and per-panel visibility settings.
- Added a dockable Character Panel and Clipboard History. Date insertion now follows the saved order and custom format.
- Added a Quill About dialog with the bundled license and expanded command-line help.

## 1.5.0-rc.20 · Development candidate

- Added Light mode, Dark mode and Follow macOS. Switch between seven dark tones or customize twelve interface colors. Each mode remembers its editor theme and icon choices.
- Added the 48-color picker to Dark Mode, toolbar colors and Style Configurator. More Colors opens the native color panel.

- Added Preferences → Print. Print and Print Now share margins, syntax colors, line numbers, form-feed page breaks and configurable headers and footers. Print defaults to the selected text when available. Print Now sends the entire document.

- Added Preferences → Editing 2, Control-click and Control-drag multi-editing, and simultaneous typing and deletion.
- Added 113 control and non-printing character labels, Unicode code point display, and CR, LF and CRLF indicators. Show Symbol settings now follow you across tabs.

- Added Preferences → Performance, file size checks before opening very large files and per-feature exceptions. Restricted files skip automatic snapshots of their contents and backup copies on save.
- Syntax highlighting now follows scrolling in unrestricted files above the previous cutoff. Word Wrap applies across tabs. Double-clicking recognized web links opens the default browser.

- Added Preferences → Delimiter with a multiline preview, custom word characters and a whitespace warning. Control-double-click selects text inside a delimiter pair.

- Restored the compact Language menu from the installer. Preferences → Language can switch to a flat menu on relaunch or hide individual languages immediately.
- Updated SQL syntax highlighting to handle configurable backslash escapes, doubled quotes, quoted text spanning lines, and case-insensitive keywords.

- Added Default Directory and Recent Files History. The File menu now restores closed files across launches. Folder drops open a workspace or load files recursively in tabs, with a prompt above 200 files.

- Added Preferences → Indentation with per-language tab width, tabs or spaces, Backspace behavior and three auto-indent modes.
- Applied tab width to the editor, indentation guides, column selection, macro navigation, whitespace conversion and status bar.

## 1.5.0-rc.19 · Development candidate

- Fixed an issue where a new edit after Save All could be grouped with an edit already saved and left unmarked.

- Added Save All Confirmation and multiple-document Save dialogs. Cancelling a close batch keeps the tabs open.
- Added live text and multi-file digest windows for all four Tools algorithms. File reads run in the background. Empty and multiple selections leave the clipboard alone.
- Added Plugins Admin with the offline 225-entry reference catalog, independent activation for the two JSON menus, local native bundle updates and a fresh-launch test.
- Added the 96 Scintilla commands and 70 default bindings from the reference shortcut table. The Scintilla shortcut dialog supports multiple bindings, staged edits and conflict checks.
- Added the Run dialog, variable expansion, saved destinations, and support for modifying and deleting saved Run entries in the Shortcut Mapper.
- Replaced the shortcut prompt with a searchable five-tab Shortcut Mapper using the extracted dialog geometry. Added persistent shortcuts for menu actions, native plugin actions and editor commands. Saved macros can also be modified, cleared or deleted from the mapper.

## 1.5.0-rc.18 · Development candidate

- Restricted status bar painting to its own bounds and added rendered C++ and XML checks to catch obscured editor content.

- Restored the Debug Info and Command Line Arguments panels with selectable text and a clipboard action for diagnostics. Added a release audit for command routing and dialog resources.

- Added Run a Macro Multiple Times and Shortcut dialogs, shared recordings across tabs, recorded cursor movement, grouped undo, saved shortcuts and repeat-until-end playback.

- Restored Window → Windows with the active pane’s document list, right-side actions, copy commands and keyboard navigation. Aligned its sorting with all ten Window menu sorts, including language type and content length in bytes.

- Replaced the Column Editor prompt with the 21-control Column / Multi-Selection Editor. Added number sequences, text insertion through the final line, virtual padding, one-step undo, Option-drag and Option+Shift+arrow selection.

- Updated the status bar with 94 verified language descriptions, original field widths at normal window sizes, grouped counts and column selection dimensions. View → Summary includes file metadata, word counts, selection details and document length in bytes.

## 1.5.0-rc.17 · Development candidate

- Enabled Smart Highlighting and matching tags in Preferences. Added visible matches across split panes, optional Find settings, tag attributes, comment and embedded-code highlighting, four-column tab stops and dotted indentation guides.

- Added the Ctrl-Tab Document Switcher, most-recently-used order, right-button scrolling and optional tab and Document Map previews. Restored the Highlighting, Cloud & Link and MISC. preference layouts, with unavailable controls disabled. Added filename-only titles, editor beep muting and Save All confirmation.

- Restored the Notepad++ editor and tab context menus, XML customization, Shift-F10, link copying and native plugin shortcuts in the popup. Token styles honor the case and whole-word preferences and accumulate until cleared. Moving to the beginning or end now respects pinned tabs.

- Restored the four omitted command IDs from the Notepad++ 8.9.9.1 installer. Quill uses Safari for the fourth browser, PowerShell 7 through Terminal when installed, a manual Quill release check and a proxy setting for that check. All 481 menu IDs are represented. Windows behavior has not been verified command by command.

- Added the toolbar overflow menu, 32-point large icons and scroll arrows for horizontal and vertical tabs. Shift-scrolling now respects the tab drag lock.

- Added Get JSON from files and APIs, with recursive file patterns, HTTP GET requests, error reports, results in a new tab, tree queries and cancellation. Recent directories and eligible URLs are stored locally.

## 1.5.0-rc.16 · Development candidate

- Added Regex search to JSON, REGEX tree input, optional comma and tab detection, three CSV header modes and source navigation for capture groups and quoted fields. The editor now exposes 23 of the 29 JSON Tools settings.

- Added the INI tree, INI theme styles, source navigation, value assignments and a local recent RemesPath queries tab.

- Added the original JSON Tools toolbar and tree icons, configurable button order, and shortcut preferences. JSON Tools takes precedence over JSON Viewer for the two shared shortcuts when enabled.

- Added the native JSON Tools Sort arrays panel with all five sort methods, reverse order, RemesPath targets, child array sorting and single-step undo. The reference is the [JsonTools v8.6 SortForm](https://github.com/molsonkiko/JsonToolsNppPlugin/blob/v8.6/JsonToolsNppPlugin/Forms/SortForm.cs).

## 1.5.0-rc.15 · Development candidate

- Added 20 JSON Tools properties, including all seven JSON formatting options. Pretty printing now defaults to four spaces. Enable remember_comments before formatting to preserve comments. Duplicate keys and unmodified number tokens retain their spelling.
- Added type icons, item counts and configurable JSON tree paths. Added optional automatic syntax checks, schema issue limits and random array size bounds.
- Extended the RemesPath evaluator with formatting, string, collection and statistical functions. The package comparison now checks all 466 cases in the v8.6 main expected-result table, including one derived from the upstream CSV regex template. It compares parsed values with numeric tolerance, without running the Windows DLL. This does not cover all error handling, nondeterministic behavior or UI interactions.

## 1.5.0-rc.14 · Development candidate

- JSON Tools now has its own Find/replace panel. Search selected branches, keys and values with literal text, regex or math. Replace all changes values only.
- RemesPath assignments modify the active document in one undo step. The worker validates edits before returning them. Edits preserve surrounding whitespace and JSON Lines separators. Added variables, loops, formatted strings, capture groups and regex replacement expressions.
- Added Tests/statement_cases.py to compare 10 assignments, 6 expected errors and 21 complex queries. Use --statement-tests with the v8.6 RemesPathTests.cs file when packaging.

## 1.5.0-rc.13 · Development candidate

- Added the JSON Tools CSV sheet with four strategies, key separator, delimiter, line endings, Boolean conversion and column order. Escape cancels the sheet and discards pending results.
- Added the RemesPath functions s_csv, to_csv and to_records. CSV export preserves the original spelling of unmodified numeric tokens.
- Added Tests/csv_cases.py and an optional --csv-tests path to JsonTabularizerTests.cs when packaging. The runner compares 29 table structures and 38 exact CSV strings from JsonTools v8.6. It normalizes a trailing decimal in one JSON5 fixture before parsing.

## 1.5.0-rc.12 · Development candidate

- Added a right-docked JSON Tools query panel for JSON and JSON Lines, preserving saved dock positions. Read-only RemesPath queries support filters, projections, grouping and sorting.
- Added source navigation for filtered values and JSON and CSV export to new tabs. Computed values have no source selection.
- Added Tests/query_cases.py for comparisons against the first result table in JsonTools v8.6 RemesPathTests.cs. Pass the test file, packaged QuillJSON helper and a report filename in that order. The comparator checks parsed JSON values with a numerical tolerance of 1e-12 and ignores formatting and object order. It excludes cases it cannot decode. It does not run the Windows plugin.

## 1.5.0-rc.11 · Development candidate

- Quill now manages restoration of the shared document window. Added a file-and-draft relaunch test after a quit timeout involving a registered document outside the tab list. The origin of that extra document is unconfirmed.
- Added local JSON schema validation, file pattern mappings, schema inference and random example generation in a native Swift helper.
- Added a dockable JSON diagnostic grid with UTF-8 positions, selection, refresh and export. Added YAML conversion and embedded JSON selection.
- Added comparison tooling for JsonTools v8.6 schema fixtures. Validation follows the plugin subset. Unsupported keywords, complex pattern generation and syntax recovery remain incomplete.

## 1.5.0-rc.10 · Development candidate

- Added namespace-aware XPath evaluation with results, source navigation and copying. Added local XSD validation with error navigation, opt-in save checks and XSLT 1.0 transformation to a new tab.
- Recovered 27 XML Tools controls from the pinned original DLL. Added a native Swift helper using the system XML libraries and a separate signing step.
- Use self-contained schemas and stylesheets. External imports, scripts, network loads and non-UTF-8 companion files remain unsupported. Windows binary plugins and full visual parity remain open.

## 1.5.0-rc.9 · Development candidate

- Separated Document List, Folder as Workspace, three Project Panels and the four plugin trees. Each can be grouped, moved, floated and closed independently.
- Added Notepad++ workspace XML, virtual folders, reference editing, workspace copies and project-scoped search and replacement. Folder browsing now supports multiple roots and refreshes expanded directories.
- Windows paths require manual mapping to a Mac path. Large directory imports can pause the UI. Native plugins and visual parity remain incomplete.

## 1.5.0-rc.8 · Development candidate

- Added resizable docks on four edges, floating panel groups, tab reordering, drag previews and double-click detachment. Panels follow the active editor when switching documents.
- Document List, folder navigation and plugin trees still share a navigator slot. They cannot all stay open at the same time. Exact visual parity and Windows plugin compatibility remain open.

## 1.5.0-rc.7 · Development candidate

- Added independent left and right tab bars with Move to Other View, Clone to Other View, focus switching, cross-view dragging and a rotatable divider.
- Separated zoom synchronization from horizontal and vertical scroll synchronization. The Document List groups files by view.
- Added dual-view recovery, including active tabs, divider placement and shared document identity. Session XML now reads and writes both mainView and subView.
- Some settings remain shared between clones. Floating docks, Windows binary plugins and full visual and behavioral comparison remain outstanding.

## 1.5.0-rc.6 · Development candidate

- Added a right-side Function List with class and method trees, sorting, filtering, refresh, per-tab state and source navigation. Adapted language definitions from the 8.9.9.1 installer and added an upstream comparison runner.
- Added document icons, optional extension and path columns, a collapsible group, sorting, keyboard navigation, single-click activation and a shared tab context menu to Document List.
- The two panels can be shown together. Floating docks and multiple independent tab groups remain incomplete. Parser comparisons cover specific fixtures. The intermittent quit timeout observed in earlier candidates remains under investigation.

## 1.5.0-rc.5 · Development candidate

- Added a searchable, expandable tree with source selection, paths, zoom and refresh for JSON and XML. JSON Viewer follows its version 2.2.0.0 dialog definitions and command sequence.
- Added Viewer formatting preferences, tab following and optional formatting on open. Ignoring comments removes them from formatted output. File changes remain in memory until saved.
- Added JSON Lines parsing and conversion, JSON string quoting and unquoting, XML attribute indentation, paths with and without positional predicates, comment handling and XML tag auto-close.
- This native implementation uses Swift bundles. Windows plugin binaries, exact dialog rendering and a full Windows behavioral comparison remain outstanding.

## 1.5.0-rc.4 · Development candidate

- Search results now retain earlier searches with folding, grouped hits, line and path copying, opening files in tabs, deletion, wrap and purge options. Refine searches in a separate results tab using the matched files or just the matched lines.
- Added the Incremental Search bar with navigation, match counting, highlighting and top or bottom placement. Rebuilt Go To and Find Characters in Range from the versioned Windows resources.
- Search history in the results pane lasts for the current process only. Reopening a stale match can require a fresh search. Character range search accepts decimal values between 0 and 255.
- The native controls and layout still differ from Windows. The project has no verified Windows differential test run or notarized public build.

## 1.5.0-rc.3 · Development candidate

- Rebuilt the five search tabs from Notepad++ 8.9.9.1 dialog 1600. Added horizontal resizing, compact mode, two search buttons, live preview, transparency, swap and copy options, and scoped mark clearing.
- Corrected directional ranges, selection handling, volatile searches and Select and Find. Added binary, octal and decimal extended escapes.
- Added numbered and named replacement references, conditional expressions, case controls, and match context. The search engine uses ICU, so Boost-specific patterns and some edge cases still differ.
- Added Replace in Files and Replace in Projects. These commands check open buffers first. Changed open tabs stay unsaved. After confirmation, closed files are updated directly without an undo history. Use a test folder or make a backup first. Projects currently use folder roots. A large replacement preview can use substantial memory.
- This build remains under evaluation. Windows differential tests, pixel parity and Apple notarization are outstanding.

## 1.5.0-rc.2 · Developer preview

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
