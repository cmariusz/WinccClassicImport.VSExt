---
applyTo: "**"
description: "WinCC Classic Import - SIMATIC WinCC V8.1 (classic) project files in the workspace: workflow, wincc_* tools and rules"
---
<!-- cmsoft:managed wincc-classic-import - Prepare Workspace of WinCC Classic Import updates this file; delete this line to keep your own version -->
# WinCC Classic Import — Workspace Instructions

## WinCC components and their files

The components are the editors of the **WinCC Explorer** navigation, in its order; their names are the folders below
`WinccImport/<project>/`.

| Component | Files below `WinccImport/<project>/` | Edit |
| --- | --- | --- |
| Tag Management | `Tag Management/Connections.csv`; `Tag Management/Structure Types/<type>.csv` (one row per member); `Tag Management/<connection>/<group>.csv` (tags) | connections: add rows (unit = channel unit); structure types: new types only (an existing type is changed in Tag Management); tags: rows = tags, `DataType` `Structure` + `StructureType` = a structure tag, its members are rows `<tag>.<member>` (they need their `Address`). |
| Graphics Designer | the **folders of the Graphics Designer** with their screens and faceplate types: `Graphics Designer/[<folder>/]<screen>.pdl` (the screen, binary) + `<screen>.xml` (its editable view) + `<screen>.outline.json` (read-only summary: objects, texts, tags used, screens / faceplate types referred to, VBS); `Graphics Designer/[<folder>/]<type>.fpt` + `<type>.outline.json`; `Graphics Designer/Resources/` (images, SVG library); `Graphics Designer/Styles/` (`Designs.xml`, `GraCS/V7Designs.xml`, `Default.pdd`, `@PROJECT.PDT`) | screens: the `.xml` (objects, properties, dynamics, events, C / VB scripts), never a `.pdl`; faceplate types: the tool `wincc_faceplate` - see `.github/instructions/wincc-classic-import-faceplates.instructions.md`; resources: replace files 1:1; styles: the XML files, reopen the Graphics Designer afterwards. A new screen is created in the folder of the Graphics Designer its workspace folder names. WinCC refers to screens and faceplate types by **name** in every folder - names are unique in the project. Search the `.outline.json` files to find where a tag, a faceplate type or a screen is used. |
| Alarm Logging | `Alarm Logging/ClassNN.csv` (single alarms), `MessageClasses.csv` (colors `#RRGGBB`), `MessageGroups.csv` | `TextN` = configuration language, `TextN@1045` = that text in language 1045 (LCID). |
| Tag Logging | `Tag Logging/Archives.csv`, `Timers.csv`, `<archive>.csv` | columns = WinCC property names. |
| Global Script | `Global Script/Functions/**/*.fct` + `.c`, `Global Script/Actions/*.pas` + `.c`, VBS modules / actions | the `.c` source of an existing function / action; it is saved **uncompiled** - compile it in Global Script. |
| Text Library | `Text Library/Texts.csv` - `Id`, `Text@<LCID>` per language (`Text@1033` English, `Text@1045` Polish ...) | change a text in its row (an empty cell keeps the text of WinCC); a new text = a row with an **empty `Id`** (WinCC gives the id - the export reports it, import Text Library again to see it); an `Id` not in the library is an error; a new `Text@<LCID>` column adds the language; texts are never deleted. Alarm texts and permission levels refer to these ids. |
| User Administrator | `User Administrator/PermissionLevels.csv`, `Groups.csv`, `Users.csv` | new users need a `Password` (WinCC never exports one); permissions of existing users are changed in the User Administrator. |
| Picture Tree | `Picture Tree/PictureTree.json` - the detected screen navigation (`Navigation`: `os-project-editor`, `custom`, read-only) and the Picture Tree (`Nodes`: areas and their screens) | `Nodes` - see `.github/instructions/wincc-classic-import-picture-tree.instructions.md`; after a new area run the OS Project Editor. |

Screen XML: a property with `<Dynamic kind="tag" tag="…" cycle="…"/>` is tag-driven; `kind="c"` / `"vbs"` hold a
script in `<Source>`; `kind="dialog"` is a Dynamic Dialog (`<Range>`, `<Bool>`, `<Bit>`). Language texts are in
`<Texts property="Text">` - the `Text` property is the current data language. Objects marked `readOnly` (customized
objects, .NET / WPF controls) cannot be created from properties: keep them, the export copies them from the
`origin` screen. Colors are numbers (`BackColor="255"` = red, BGR). Coordinates are pixels.

ActiveX controls of WinCC (`type="HMIActiveXControl"` with `progId`, e.g. the trend control
`CCAxOnlineTrendControl.AxOnlineTrendControl.1`, the alarm control) can be created from the XML. Their lists - trend
windows, time / value axes, trends, columns, toolbar buttons - are in `<Lists><List name="Trend"><Item name="…">` with
the properties of each element (`TrendTagName`, `TrendColor` …); the export adds, renames and removes elements to
match the file (by position), then writes their properties. A trend of Tag Logging: `TrendProvider` 1,
`TrendTagName` `<archive>\<archive tag>`; the range of the time axis `TimeAxisRangeType` 0 with
`TimeAxisTimeRangeFactor` × `TimeAxisTimeRangeBase` (ms) - 5 × 60000 = the last 5 minutes. The archive and its archive
tags: `Tag Logging/Archives.csv` (`Type` 131073 = process value archive) and `Tag Logging/<archive>.csv` (`Type` 65537
analog, `NameProcTag` the tag, `Archiving` 8388610 cyclic, `TriggerArchiving` / `TriggerScan` a timer, e.g. `1 second`).

Screen frame, start screen, names with `@` / `@@`, navigation and the group displays opened from faceplate instances
(a frame of picture windows): `.github/instructions/wincc-classic-import-screen-navigation.instructions.md`.
Which navigation the project uses - own screens or OS Project Editor + Picture Tree: the type of the component Picture Tree
(`wincc_list_devices`); the OS Project Editor way: `.github/instructions/wincc-classic-import-picture-tree.instructions.md`.

## Project Description

The file `.github/ProjectDescription.md` describes the automation project of this workspace. It is shared with the
other CMsoft add-ons of the workspace — keep their parts.

**Rule:** When a change affects the structure of the project (objects added, removed or renamed, communication,
data flow), **always** update `.github/ProjectDescription.md`.

**Rule:** If `.github/ProjectDescription.md` is empty, still the template text or does not exist, and you analyze
the project, **always** fill it in before proceeding — with **Mermaid diagrams** of the structure, the
communication and the data flow.

## Workspace layout

| Path | Content |
| --- | --- |
| `WinccImport/<project>/<component>/…` | The objects imported from WinCC. |
| `.wincc/` | State files of the MCP server and the CLI bridge (port, token) — never commit them. |
| `Tools/`, `UserFiles/` | Your scripts and their output (`UserFiles/` is git-ignored). |

## Workflow

1. **Connect**: `wincc_connect`; with several projects `wincc_list_projects`, `wincc_select_project`.
2. **Inspect**: `wincc_list_devices`, `wincc_list_items`.
3. **Import** into the workspace: `wincc_import_item`, `wincc_import_device`.
4. **Edit** the imported files.
5. **Check** the edited file: `wincc_check_file` - C scripts compiled by the C compiler of WinCC, VB scripts by the
   VBScript engine, properties, tags and references checked; fix every error (its lines are given) and check again.
   `wincc_export_file` runs the same check and refuses a file with errors.
6. **Export** back to WinCC: `wincc_export_file` (it asks before it overwrites objects).
7. **Compile**: `wincc_compile`, then `wincc_get_problems` — fix and repeat until the build is clean.

## Tags from TIA Portal

The tags of an S7-1200 / S7-1500 come from its **SIMATIC SCADA export** (a `.zip`): CMsoft Import for TiaPortal writes
it with `tia_export_wincc_tags` (`TiaExport/.../WinccTagExport/<PLC>.zip`), TIA Portal with *Export to SIMATIC SCADA*.

1. Change the PLC in TIA Portal, compile it, `tia_export_wincc_tags`.
2. `wincc_import_tia_tags` (no `filePath`: the newest export of TIA Import in the workspace; `blocks` = only some data
   blocks / tag tables; `dryRun` = only the workspace files). A data block member becomes `<DB>_<member>`, a PLC tag
   keeps its name, an array element is `<name>_<index>` - with the symbolic address of the S7-1200/1500 connection
   (`connection`: default the one named like the PLC). The tags are in `Tag Management/<connection>/<connection>.csv`.
   A member of a structure is `<DB>_<structure>_<member>`. With `structures: true` a structure of a PLC data type
   (UDT) becomes instead the structure tag `<DB>_<structure>` of the structure type named like the UDT (created when
   missing: `Tag Management/Structure Types/<UDT>.csv`; a type WinCC has is kept - add internal members such as text
   references there), members `<DB>_<structure>.<member>` - one structure tag per object, the way faceplates and
   stations address an object (`TagPrefix` = `<DB>_<structure>.`).
3. Use the tags in screens; `skipped` lists what was not imported (date / time types; a structure whose members
   differ from its type).

Never edit the `Address` of these tags by hand - import again after the PLC changed; settings made in WinCC (limits,
start values, scaling, group) are kept.

## Changes while WinCC Runtime is active (verified on WinCC V8.1)

Most exports work with Runtime active - do not restart it for a test unless the list below says so.

| Change | With Runtime active |
| --- | --- |
| Screens (`.xml` of the Graphics Designer) | yes - a screen is read from its file when a window selects it **again**: close and reopen a popup / picture window. The screen a window already shows is **not** reloaded by selecting the same screen (clicking its own area button): select another screen in that window first, then the changed one. |
| Tags, structure tags, new members (Tag Management) | yes - created and changed at once. **Deleting** tags or structure types is refused (`This Operation is not allowed while project is in runtime`): deactivate Runtime first. |
| Tag Logging: a new archive, new archive tags | yes - archived at once (a trend shows them without a restart). |
| Faceplate types (`wincc_faceplate` write-content, import-interface) | **no** - Runtime loads the types when it starts: deactivate and activate Runtime. |
| Picture Tree / OS Project Editor (new areas, the frame) | **no** - restart Runtime (after the OS Project Editor). |
| Another WinCC project | deactivate Runtime first and **wait** until the deactivation has finished before anything else (WinCC hangs otherwise). |

Never end WinCC Runtime processes (PdlRt, PassDBRT, CCDmRt ...) by hand - the data manager keeps a dead registration
and Runtime cannot be activated again; deactivate it in WinCC Explorer.

## Rules

- Always connect first; check a file before its export (`wincc_check_file`); after every export compile and read the problems.
- Never bypass a confirmation dialog and never delete or move user files unless asked.
- Validate every change in WinCC before it is downloaded to a controller.
