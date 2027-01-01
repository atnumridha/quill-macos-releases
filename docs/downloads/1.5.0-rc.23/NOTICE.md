# Quill notices

Quill is an independent macOS editor by the Quill contributors. This distribution is licensed under GNU GPL version 3 only. The complete license is in LICENSE. The Swift editor, plugin implementations, packaging, and original feather icon are maintained separately from Notepad++.

## Upstream work

PluginCatalog.plist contains plugin names, versions, author credits and homepages from the Notepad++ [plugin list](https://github.com/notepad-plus-plus/nppPluginList) 2.0 for x64. Run `python3 plugin_list.py /path/to/nppPluginList.dll` with binspec 0.10.0 to regenerate the metadata from resource 101. Quill does not redistribute the DLL or its Windows plugins.

Notepad++ 8.9.9.1 is copyright Don HO and contributors. The project retains its original notice in NotepadPlusPlus-LICENSE.txt. Upstream source is available at https://github.com/notepad-plus-plus/notepad-plus-plus/tree/v8.9.9.1. This release adapts menu and dialog resources, shortcut tables, icons, language configuration and completion data for an independent AppKit interface. These adaptations were prepared on 2026-12-31. The Scintilla shortcut catalog in SciCommand.swift was generated from the ScintillaKeyDefinition table of PowerEditor/src/Parameters.cpp at upstream commit 066c93ac06e2f8d59c5e5f442e60d8306b603163. DarkMode.swift adapts the palettes in NppDarkMode.cpp. ColorPopup.swift adapts the 48 colors and multi-column arrangement in ColourPopup.cpp and ColourPopup.rc. Tab button states and focus colors follow PowerEditor/src/WinControls/TabBar/TabBar.cpp. Tab buttons, monitoring icons, dark toolbar and document icons are extracted from the same 8.9.9.1 release. The included property lists and icon files are the editable data used by this build.

The Multi-Instance & Date preferences adapt dialog 6150 from the binspec export. Date and session behavior follow Notepad++ NppCommands.cpp, Common.cpp, preferenceDlg.cpp, winmain.cpp and NppIO.cpp. The native Character Panel uses character labels and HTML entity mappings adapted from asciiListView.cpp and column definitions from ansiCharPanel.cpp. Clipboard History follows the list interaction in clipboardHistoryPanel.cpp.

The margin geometry, language exclusions and fold actions adapt PowerEditor/src/ScintillaComponent/ScintillaEditView.cpp and ScintillaEditView.h. Toolbar/bookmark14.rgba and Toolbar/bookmark18.rgba contain the corresponding bookmark arrays from PowerEditor/src/rgba_icons.h, copyright © 2021 Don HO, licensed under GPL version 3 or later.

The native user-defined language editor adapts the control layouts of dialogs 20000 through 26000 from the binspec export and uses the tab labels and control mappings from Notepad++ UserDefineDialog.cpp. The Swift lexer and XML catalog are Quill implementations.

The File Association page uses dialog 4000 and the extension groups in Notepad++ regExtDlg.cpp. The network session warning uses dialog 1770 and follows the choices in Parameters.cpp. Quill uses macOS application defaults and existing mounted shares.

The special window modes, dock gestures, Document Map, document previews and workspace editing adapt behavior from Notepad_plus.cpp, DockingCont.cpp, documentMap.cpp, documentSnapshot.cpp and ProjectPanel.cpp. The restore control and path dialog use layouts from resources 2410 and 3200.

The About Quill panel uses the layout of dialog 1700 with Quill’s identity, release site and GPLv3 license.

The Debug Info and Command Line Arguments panels adapt the layouts of Notepad++ dialogs 1750 and 1755. Quill supplies its own macOS-specific instructions and diagnostics.

The native macro dialogs use the binspec layouts for dialogs 5000 and 8000. The recording state, repeat options and progress checks are adapted from Notepad++ RunMacroDlg.cpp, NppCommands.cpp, NppBigSwitch.cpp and Notepad_plus.cpp under GPLv3.

Window → Windows uses dialog 7000 from the binspec export. The layout, document sorting and selection behavior are adapted from Notepad++ WindowsDlg.cpp and WindowsDlg.rc under GPLv3.

The Column / Multi-Selection Editor uses the layout recovered from dialog 2020 by binspec. Its behavior is adapted from Notepad++ columnEditor.cpp, ScintillaEditView.cpp and NppCommands.cpp under GPLv3.

StatusLabels.plist contains language descriptions from Notepad++ 8.9.9.1. The generator checks the language table against the extracted editor and its binspec export. Status and Summary behavior is adapted from Notepad_plus.cpp, NppCommands.cpp and ScintillaEditView.cpp under GPLv3.

The default editor and tab context menus are derived from the UTF-8 XML embedded in Notepad++ 8.9.9.1 and its tabContextMenu_example.xml. The recovery script retains the active item definitions and omits comments. Quill adapts the platform-specific labels when displaying those menus.

The reference installer has SHA-256 ce3267f5c4e7e42f847e00f4b20234da6150647203033cdde34a69593efc3152. The release includes neither the Windows editor nor its DLLs. OriginalPlugins.json records versioned references to the optional XML Tools, JSON Tools and JSON Viewer packages. Their names identify the features being compared. The implementations in Plugins are written in Swift. JSON Viewer commands share the JSON Tools bundle. Quill has no affiliation with or endorsement from Notepad++ or the plugin maintainers.

Each public binary release must include a matching source archive containing all build inputs and instructions. The Git history of the development repository is private. Anyone receiving the GPL-covered code may exercise the rights in LICENSE, including redistribution. Charging for distribution, installation, support and training is compatible with this model. No warranty is provided except as required by applicable law.

PluginControls.plist and Toolbar/JSONViewer include dialog metadata and icons extracted with binspec from JSON Viewer 2.2.0.0, copyright 2016 Kapil Ratnani. See JSONViewer-LICENSE.txt for its MIT license. Viewer.swift adapts tree interactions from https://github.com/NPP-JSONViewer/JSON-Viewer/tree/959bb6646e17df97a548bbf422fb13192f9c35e4/src/NppJsonViewer to Swift. PluginControls.plist, XMLToolbar.plist and Toolbar/XMLTools contain adapted dialog metadata, button registrations and 57 unmodified toolbar images from XML Tools 3.1.1.13 (Copyright © 2005–2022, XML Tools contributors) under GPLv3. Quill adapts these controls to AppKit. The native XML formatting, automatic language detection and batch commands follow the XML Tools 3.1.1.13 QuickXml formatter, ToolsEditor.cpp, nppMenu.cpp and nppHelpers.cpp. XMLPath.swift and XMLOptions.swift adapt the path, status and property grid behavior from QuickXml, ToolsXPath.cpp and OptionsDlg.cpp. XMLAnnotations.swift and XMLDialogs.swift adapt error navigation, presentation and clearing from ToolsErrors.cpp, ToolsXmlValidate.cpp, MessageDlg.cpp and XMLTools.cpp. PluginToolbar.swift follows the button registration order from XMLTools.cpp and resource.h. The toolbar visibility reader follows Notepad++ ToolBar.cpp. See LICENSE and https://github.com/morbac/xmltools/tree/3.1.1.13 for the original resources. Run `python3 plugin_resources.py <folder>` with binspec and the pinned NPPJSONViewer.zip, NPPJSONViewer.dll, XMLTools.zip and XMLTools.dll to regenerate the definitions. QuillXML links to the libxml2 and libxslt libraries provided by macOS.

Toolbar/JsonTools contains unmodified toolbar and tree artwork from [JsonToolsNppPlugin v8.6](https://github.com/molsonkiko/JsonToolsNppPlugin/tree/v8.6/JsonToolsNppPlugin/Resources), copyright 2022–2026 Mark Johnston Olson. These files retain their Apache License 2.0 terms in JSONTools-LICENSE.txt.

JsonToolsNppPlugin v8.6 by molsonkiko and contributors is the behavior reference for the independent Swift schema helper, JSON commands, settings, query evaluator, diagnostic grid and JSON dialogs. Tests/schema_cases.py reads separately supplied test inputs from https://github.com/molsonkiko/JsonToolsNppPlugin/tree/v8.6. The upstream C# tests and third-party sample documents are not bundled.

FunctionRules.plist adapts the Notepad++ 8.9.9.1 installer’s functionList definitions to Foundation regular expressions. The adaptation script is function_rules.py. The comparison runner in Tests/Functions uses the upstream PowerEditor/Test/FunctionList folder separately and normalizes Windows line endings.
