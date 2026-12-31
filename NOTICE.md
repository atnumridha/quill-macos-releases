# Quill notices

Quill is an independent macOS editor by the Quill contributors. This distribution is licensed under GNU GPL version 3 only. The complete license is in LICENSE. The Swift editor, plugin implementations, packaging, and original feather icon are maintained separately from Notepad++.

## Upstream work

Notepad++ 8.9.9.1 is copyright Don HO and contributors. The project retains its original notice in NotepadPlusPlus-LICENSE.txt. Upstream source is available at https://github.com/notepad-plus-plus/notepad-plus-plus/tree/v8.9.9.1. This release adapts menu and dialog resources, shortcut tables, icons, language configuration and completion data for an independent AppKit interface. These adaptations were prepared on 2026-12-31. The included property lists and icon files are the editable data used by this build.

The default editor and tab context menus are derived from the UTF-8 XML embedded in Notepad++ 8.9.9.1 and its tabContextMenu_example.xml. The recovery script retains the active item definitions and omits comments. Quill adapts the platform-specific labels when displaying those menus.

The reference installer has SHA-256 ce3267f5c4e7e42f847e00f4b20234da6150647203033cdde34a69593efc3152. The release includes neither the Windows editor nor its DLLs. OriginalPlugins.json records versioned references to the optional XML Tools, JSON Tools and JSON Viewer packages. Their names identify the features being compared. The implementations in Plugins are written in Swift. JSON Viewer commands share the JSON Tools bundle. Quill has no affiliation with or endorsement from Notepad++ or the plugin maintainers.

Each public binary release must include a matching source archive containing all build inputs and instructions. The Git history of the development repository is private. Anyone receiving the GPL-covered code may exercise the rights in LICENSE, including redistribution. Charging for distribution, installation, support and training is compatible with this model. No warranty is provided except as required by applicable law.

PluginControls.plist reproduces dialog metadata from JSON Viewer 2.2.0.0, copyright 2016 Kapil Ratnani. See JSONViewer-LICENSE.txt for its MIT license. The same file contains adapted XML Tools 3.1.1.13 dialog metadata (Copyright © 2005–2022, XML Tools contributors) under GPLv3. Quill adapts these controls to AppKit. See LICENSE and https://github.com/morbac/xmltools/tree/3.1.1.13 for the original resources. Run `python3 plugin_resources.py <folder>` with binspec and the pinned NPPJSONViewer.zip, NPPJSONViewer.dll, XMLTools.zip and XMLTools.dll to regenerate the definitions. QuillXML links to the libxml2 and libxslt libraries provided by macOS.

Toolbar/JsonTools contains unmodified toolbar and tree artwork from [JsonToolsNppPlugin v8.6](https://github.com/molsonkiko/JsonToolsNppPlugin/tree/v8.6/JsonToolsNppPlugin/Resources), copyright 2022–2026 Mark Johnston Olson. These files retain their Apache License 2.0 terms in JSONTools-LICENSE.txt.

JsonToolsNppPlugin v8.6 by molsonkiko and contributors is the behavior reference for the independent Swift schema helper, JSON commands, settings, query evaluator, diagnostic grid and JSON dialogs. Tests/schema_cases.py reads separately supplied test inputs from https://github.com/molsonkiko/JsonToolsNppPlugin/tree/v8.6. The upstream C# tests and third-party sample documents are not bundled.

FunctionRules.plist adapts the Notepad++ 8.9.9.1 installer’s functionList definitions to Foundation regular expressions. The adaptation script is function_rules.py. The comparison runner in Tests/Functions uses the upstream PowerEditor/Test/FunctionList folder separately and normalizes Windows line endings.
