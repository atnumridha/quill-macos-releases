# Privacy

Quill edits local files. The editor has no analytics, advertising SDK, sign-in requirement, or automatic license checks. Changes to settings are stored through macOS preferences. macOS may maintain recent documents, saved state, and diagnostic reports. Clipboard commands use the system clipboard. Saved macros can include text you typed.

Quill keeps the last Open or Save As directory, any custom default directory and up to 30 recently closed file paths in local preferences. The history defaults to 10 entries. To remove Quill’s closed file paths, use Empty Recent Files List in the File menu. Set the maximum to 0 in Preferences → Recent Files History to stop keeping them. If you turn off Don’t check at launch time, Quill checks whether each path exists at startup. This may access mounted network drives. These controls are independent of macOS recent documents and Quill session recovery.

The current macro remains in memory across tabs. Saving a macro stores its name, optional shortcut, recorded text and navigation steps in macOS preferences. Do not record secrets. Modify Shortcut/Delete Macro removes a saved entry. Starting a new recording clears the current in-memory steps.

Digest windows process text and files locally. Closing a digest window keeps its fields in memory until Quill quits. Copying results from a batch includes file names.

XML Tools displays path and identity attribute values locally in the status bar unless you disable the display or clear the attribute list in Options. Current XML Path commands copy the path to the system clipboard.

The XML Tools About dialog links to the upstream project on GitHub. Its Donate button opens the original XML Tools project's PayPal page in your browser. Neither link includes document data. JSON Viewer credits include upstream links and an email address that opens your mail client.

Plugins Admin searches a bundled offline catalog. The repository link opens GitHub in your browser. Native plugin registrations, activation state and selected revisions are stored locally in preferences. Removing a plugin leaves the files in place. Imported plugins run with the editor’s access to documents and files.

The Shortcut Mapper stores key assignments locally. Saved Run commands store the name, unexpanded destination and shortcut in macOS preferences until deleted. The Run field history lasts for the current session. Opening a web address sends any expanded text in that URL to the browser and potentially the destination site. Keep sensitive document content out of URLs.

Column Editor saves numeric settings locally in macOS preferences. Its text input stays in memory for the app session. Once inserted, the text is part of the document and follows the normal save and recovery settings.

Workspace roots, project file paths, virtual folder names and a local copy of each project tree, including unsaved project edits, are kept in macOS preferences. Workspace XML contains file references and may include absolute paths. Check these paths before sharing a workspace. To clear a project tree, choose New Workspace in that panel. Remove All clears the Folder as Workspace list.

JSON Tools stores up to 16 recent RemesPath queries locally in `~/Library/Application Support/Quill/JsonTools/recentRemesPathQueries.json5` on quit or when you open query history. Queries can contain literal values from your data. To remove the history, quit Quill and delete this file.

Get JSON from files and APIs reads matching files in the chosen directory. Send API requests makes HTTP GET requests to the entered URLs with an ephemeral session. It sends no editor text or local files. The URL, including any query parameters, is visible to the destination. Prefer HTTPS and avoid entering secrets. Quill stores up to ten recent directories and ten successful URLs without query strings or fragments in local preferences. Results and error tabs contain full source paths and URLs and are subject to draft recovery.

JSON schema validation reads local files selected in the picker or listed in ~/Library/Application Support/Quill/JsonTools/schemasToFnamePatterns.json. That file can contain private paths and filename patterns. Remove a mapping to disable that automatic validation rule. Quill sends document text to its bundled JSON helper through local pipes. The helper does not retrieve remote schema references.

XML validation and transformation read the local files you select. Quill passes the document and inputs to its bundled Swift helper through local pipes. The helper denies external loads and disables stylesheet file and network access. The schema path is remembered for the open document only.

Update Quill contacts the project’s public GitHub Pages site only on request. The check sends no document text, paths or installed version. A custom proxy host and port are stored in local preferences until cleared. View Releases opens the site in your browser. PowerShell passes the saved file’s parent directory to Terminal using a local Apple event. The directory can be visible in shell history.

By default, closing Find or quitting with it open saves the search options, window size and position, and up to ten recent entries each for search terms, replacements, file filters and directories. These values are stored unencrypted in local macOS preferences. Entries longer than 2,047 UTF-16 units are excluded from saved history. Right-click any tab in the Find window to clear the histories or turn off Remember Searches Between Launches. Turning retention off removes the saved histories while leaving the current fields and lists in memory. Settings and window geometry still persist.

Search on Internet sends the selected words to the chosen search provider when invoked. Browser, help, and launch commands can open external applications. Search in Files reads matching local files, including files in folders managed by your sync provider.

The native extension loader runs imported code inside the app with your user permissions. Only import trusted bundles. Third-party extensions and external applications may handle information under their own policies. The XML formatter rejects DOCTYPE declarations and disables external entity resolution.

Clipboard History keeps recent text copied or cut in Quill in memory. Quill saves panel visibility and plugin panel names in local preferences. Secondary processes share these settings but receive no clipboard history. When you enable automatic saving for loaded sessions, Quill updates the selected XML file with saved-file paths, view settings and tab positions on quit. User-defined languages are saved as XML under the Quill application support folder.

When you confirm a file association change, Quill asks macOS to set the default application for the file type. Quill stores the previous application path and custom extensions in local preferences. Network session choices and trusted server names are also local. Quill consults the mounted-volume list to translate supported network paths. Opening a file on an existing share can cause network activity. Reset session network choices in Preferences → MISC.

## Session recovery

By default, Quill remembers open paths, tab state, selections and unsaved text in a local, unencrypted file at `~/Library/Application Support/Quill/backup/session.plist`. It checks for changes every seven seconds. Quitting with session snapshots enabled can leave edits in this file without saving them to the original documents. Save important work explicitly. Only one running instance can own recovery at a time.

File-backed documents opened under Large File Restriction keep their paths and view state in the session. Their unsaved text is excluded from periodic snapshots and automatic save-time backups are skipped. Save changes explicitly before closing the file.

In Preferences → Backup, turn off session snapshots to remove draft text from the current recovery file or turn off session memory to remove the entire recovery file. These actions leave open documents in memory. Backup on save is off by default. If enabled, it writes separate .bak files that remain until you remove them. Exported session XML includes file paths and view state and excludes draft content.
