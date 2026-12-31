# Privacy

Quill edits local files. The editor has no analytics, advertising SDK, sign-in requirement, or automatic license checks. Changes to settings are stored through macOS preferences. macOS may maintain recent documents, saved state, and diagnostic reports. Clipboard commands use the system clipboard. Saved macros can include text you typed.

Search on Internet sends the selected words to the chosen search provider when invoked. Browser, help, and launch commands can open external applications. Search in Files reads matching local files, including files in folders managed by your sync provider.

The native extension loader runs imported code inside the app with your user permissions. Only import trusted bundles. Third-party extensions and external applications may handle information under their own policies. The XML formatter rejects DOCTYPE declarations and disables external entity resolution.

## Session recovery

By default, Quill remembers open paths, tab state, selections and unsaved text in a local, unencrypted file at `~/Library/Application Support/Quill/backup/session.plist`. It checks for changes every seven seconds. Quitting with session snapshots enabled can leave edits in this file without saving them to the original documents. Save important work explicitly. Only one running instance can own recovery at a time.

In Preferences → Backup, turn off session snapshots to remove draft text from the current recovery file or turn off session memory to remove the entire recovery file. These actions leave open documents in memory. Backup on save is off by default. If enabled, it writes separate .bak files that remain until you remove them. Exported session XML includes file paths and view state and excludes draft content.
