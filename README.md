# CMsoft Import for WinCC classic

🌐 **[www.cmsoft.com.pl](https://www.cmsoft.com.pl)** — all CMsoft extensions, the shop and contact

<!-- VERSION-BADGE -->
[![Version](https://img.shields.io/badge/version-1.3.0-blue)](https://marketplace.visualstudio.com/items?itemName=MariuszCzyrnek.wincc-classic-import)
<!-- /VERSION-BADGE -->

Import, edit, export and compile SIMATIC WinCC V8.1 (classic) projects - screens, tags, alarms, text lists - from VS Code, with Copilot tools and an MCP server.

Work on your **SIMATIC WinCC V8.1 (classic)** projects from Visual Studio Code: browse the
project, import objects into the workspace, edit them with the tools you
like (Copilot included), export them back and compile — or let an AI agent do
the round trip through the built-in Language Model tools and MCP server.

[![AI Works with WinCC 8.1: Converting WinCC Unified to WinCC Classic, a Real Example - watch on YouTube](https://img.youtube.com/vi/ugC8AJmD2Wk/maxresdefault.jpg)](https://youtu.be/ugC8AJmD2Wk)

▶ [Watch on YouTube](https://youtu.be/ugC8AJmD2Wk): an AI agent converts a WinCC Unified HMI from TIA Portal V20 to
WinCC Classic V8.1 with this extension and CMsoft Import for TiaPortal — 16 screens, 6 faceplate pop-ups, 1,372 PLC
tags and 1,212 alarms — and the result runs in WinCC Runtime with a real S7-1500.

> **Requirements:** Windows, SIMATIC WinCC V7.5 / V8.x (classic) (Siemens AG) installed and licensed —
> the extension drives it through the programming interfaces of WinCC (Graphics Designer automation, HMIGO and the
> C interfaces of WinCC/ODK) and does not replace it. You need every Siemens license these uses require on your
> computer — see [Siemens licenses](#siemens-licenses-your-responsibility).
> Nothing else — no Node.js, npm or build tools: the extension comes ready to
> run, and VS Code provides its runtime.

## Features

| | FREE | PRO |
|---|:-:|:-:|
| Connect to WinCC, browse the project structure, compile | ✅ | ✅ |
| Import objects and components into the workspace | up to 10 objects per operation | ✅ unlimited |
| Export edited files back to WinCC | up to 10 objects per operation | ✅ unlimited |
| Next import or export | 15 minutes after the previous | ✅ at once |
| Compile after an export (Always / Ask) — in FREE: **Compile Component** | ⛔ | ✅ |
| Copilot tools (`wincc_*`), `@wincc` chat participant, MCP server, CLI bridge | ⛔ | ✅ |
| Prepare Workspace — instructions for AI agents in the workspace | ⛔ | ✅ |
| Faceplate types: interface as JSON, content as an editable screen, new types | ⛔ | ✅ |
| Tags from TIA Portal: the SIMATIC SCADA export of an S7-1200 / S7-1500 into Tag Management | ⛔ | ✅ |
| Fast outline of every screen (`<screen>.outline.json`: objects, texts, tags, references, VBS) | ✅ | ✅ |
| Check File before an export (C compiler of WinCC, VBScript, project references) | ✅ | ✅ |
| Preview of `.pdl` / `.fpt` (screens and faceplate types drawn) and `.fct` / `.pas` (C source) in VS Code | ✅ | ✅ |

**FREE plan limits** — the same as in CMsoft Import for TiaPortal: one operation
(one command such as importing an object, a component or the whole project,
or exporting a file) moves at most 10 objects in either direction, and the next
import or export is available 15 minutes after the previous one has ended, in
every VS Code window and after a restart. An operation over the limit is
refused before anything is read or changed, and the dialog says what the limit
is and when the next operation is possible. PRO and the free trial have no
limits.

PRO comes as a monthly or yearly subscription per seat, or as a one-day pass
(paid once, no renewal — for a single job), with a free trial. One
license can cover several computers: the purchase page asks for the number, and
**Change seats…** in the license panel changes it later. **Release license from
this computer** and **I already have a license** move a license to another
computer — see **CMsoft Import for WinCC classic: Manage License / Subscription** and the
shared **CMsoft** item in the status bar.

## Getting started

1. Open a folder (the projects are imported into `<folder>/WinccImport/`).
2. Open the **CMsoft Import for WinCC classic** view in the activity bar and click **Connect**.
3. In the **Project** view, import a component or a single object. The components are the editors of the
   **WinCC Explorer** navigation, in its order - Tag Management, Graphics Designer (with its folders), Alarm Logging,
   Tag Logging, Global Script, Text Library, User Administrator, Picture Tree - and the workspace has the same folders:
   `WinccImport/<project>/Graphics Designer/<folder>/<screen>.pdl`, `.../Tag Management/Structure Types/<type>.csv` ...
4. Edit the imported file, right-click it → **Export File to WinCC**,
   compile, and read the results in the **Problems** panel. Imports and exports list
   there what they could not transfer: an object WinCC did not import (a click opens
   *Import from WinCC.log* with the whole message), a file it refused.

No WinCC at hand? Turn on `winccClassicImport.demoMode` and connect to a
simulated project.

**Faceplate types** — WinCC lets no automation open a `.fpt`; the extension edits
the file itself. Right-click a faceplate type in the **Project** view (or a `.fpt`
in the Explorer): **Faceplate: Show Info**, **Edit Interface (JSON)** — then
**Write Interface to WinCC** on the `<type>.interface.json` — **Edit Content as
Screen** — edit `<type>_fpview.xml`, then **Write Content to WinCC** on it — and
**New Type from This...**. Every write keeps a copy of the type in
`.wincc/backups/faceplates`; close the type in the Graphics Designer first.

**Check before an export** — right-click a screen `.xml` or a Global Script `.c`
→ **Check File (WinCC)**, or just export it: every C script is compiled by the C
compiler of WinCC, every VB script parsed by the VBScript engine of Windows, the
object properties, tags, faceplate types and screens are checked against the
project. The CSV files of Alarm Logging (single alarms, message classes, groups)
and the tag files are checked against Alarm Logging and the tags of the project
(columns, duplicates, classes, types, trigger tags and their bits, priorities,
connections). Errors stop the export and are listed in the **Problems** panel with
their lines (`winccClassicImport.checkBeforeExport` turns the automatic check off).

**A screen changed in WinCC after its import** — the XML view of a screen records
which state of the screen it was made from. If the screen was changed in WinCC since
(in the Graphics Designer, or by another export), **Export File to WinCC** does not
overwrite those changes silently: it asks first — *Overwrite the Changes in WinCC*,
or cancel and import the screen again to edit its current state. AI agents get the
same refusal and pass `force` to overwrite. After an export the `.pdl`, the outline
and the XML in the workspace describe the screen as it is in WinCC.

**Screen outlines** — every import of screens writes `<screen>.outline.json` next to
the `.pdl`: objects, texts, the tags used, the screens and faceplate types referred
to and the VBS scripts, read from the file in milliseconds (a whole project in
seconds). Turn it off with `winccClassicImport.screenOutline`.

**Preview** — a screen (`.pdl`) or faceplate type (`.fpt`) opens as a drawing instead of
"the file is not displayed": from its XML view (colors, fonts, texts, lines - import the
screen alone to get one) or from its outline (positions and texts). Faceplate instances
show their type, picture windows their screen; a click on an object opens it in the XML
view. A project function / action (`.fct` / `.pas`) shows its C source. Customized
objects and ActiveX / .NET controls are drawn as labeled boxes, dynamics with their
configured value. A file VS Code opened as text before: *Reopen Editor With... > WinCC Preview*.

## AI assistants

- **Copilot / VS Code chat:** the `wincc_*` Language Model tools, or ask
  `@wincc`. Exports ask for confirmation unless
  `winccClassicImport.lmTools.autoConfirmExports` is on.
- **MCP clients** (Claude Code, Claude Desktop, other agents): the extension
  runs a localhost MCP server (Streamable HTTP, `winccClassicImport.mcp.enabled`,
  on by default). The endpoint and its Bearer token are written to
  `.wincc/mcp.json`. VS Code 1.99+ discovers it by itself. MCP clients
  act without confirmation dialogs.
- **Tags from TIA Portal** (PRO): `wincc_import_tia_tags` takes the tags of a PLC from its SIMATIC SCADA
  export - written by CMsoft Import for TiaPortal (`tia_export_wincc_tags`) or by *Export to SIMATIC SCADA* in TIA
  Portal - into Tag Management: `<DB>_<member>` with the symbolic addresses, as *Import from TIA* of WinCC; with
  `structures` a structure of a PLC data type (UDT) becomes a WinCC structure tag of a structure type named like the UDT.
- **Scripts** (PRO): the opt-in CLI bridge (`winccClassicImport.cli.enabled`),
  endpoint and token in `.wincc/cli.json` — see below.
- **Prepare Workspace** (PRO) puts the instructions for AI agents into the
  workspace: `.github/instructions/wincc-classic-import.instructions.md` (Copilot applies
  it to every file), `wincc-classic-import-cli.instructions.md`, `Tools/wincc_cli_example.py`,
  and a section of this extension in `AGENTS.md`, `CLAUDE.md`,
  `.github/copilot-instructions.md`, `.gitignore` and `Tools/README.md` — next
  to the sections of the other CMsoft extensions; your own text stays.

The CLI bridge is plain HTTP, so any language works — PowerShell needs
nothing else installed:

```powershell
$s = Get-Content .wincc/cli.json | ConvertFrom-Json
$h = @{ Authorization = "Bearer $($s.token)" }
Invoke-RestMethod -Method Post -Uri "http://$($s.host):$($s.port)/api" -Headers $h -ContentType 'application/json' `
                  -Body '{"command":"current_project","args":{}}'
```

The extension also ships a command-line helper, which runs on the runtime
built into VS Code — no Node.js needed. Put this function into your
PowerShell profile (`notepad $PROFILE`) and call it from the workspace folder:

```powershell
function wincc-classic-import {
    # VS Code keeps its extensions in .vscode\extensions, VSCodium in .vscode-oss\extensions
    $cli = Get-ChildItem "$env:USERPROFILE\.vscode\extensions", "$env:USERPROFILE\.vscode-oss\extensions" `
               -Directory -Filter 'MariuszCzyrnek.wincc-classic-import-*' -ErrorAction SilentlyContinue |
           ForEach-Object { Get-Item (Join-Path $_.FullName 'scripts\wincc-classic-import-cli.js') -ErrorAction SilentlyContinue } |
           Sort-Object LastWriteTime | Select-Object -Last 1
    # the editor's own executable: Code.exe (VS Code) or VSCodium.exe, found through `code` / `codium` on the PATH
    $editor = Get-Command code, codium -ErrorAction SilentlyContinue | Select-Object -First 1
    $exe = Get-ChildItem (Split-Path (Split-Path $editor.Source)) -Filter '*.exe' |
           Where-Object { $_.Name -in 'Code.exe', 'VSCodium.exe' } | Select-Object -First 1
    $env:ELECTRON_RUN_AS_NODE = '1'   # the editor works as Node.js while this is set
    try { & $exe.FullName $cli.FullName @args | ForEach-Object { $_ } }   # the pipe makes PowerShell wait for the answer
    finally { Remove-Item Env:ELECTRON_RUN_AS_NODE }
}

wincc-classic-import current_project --pretty
```

If the editor was installed without *Add to PATH*, set `$exe` to its executable
instead — for example `$exe = Get-Item "$env:LOCALAPPDATA\Programs\Microsoft VS Code\Code.exe"`
or `$exe = Get-Item "C:\Program Files\VSCodium\VSCodium.exe"`.

AI-generated changes are your responsibility: review and test them before they
reach a real machine.

## Settings

| Setting | Default | |
|---|---|---|
| `winccClassicImport.demoMode` | `false` | simulated project instead of WinCC |
| `winccClassicImport.importFolderName` | `WinccImport` | folder in the workspace the projects are imported into |
| `winccClassicImport.autoConnect` | `false` | connect when a workspace opens |
| `winccClassicImport.compileAfterExport` | `ask` | compile after an export (PRO) |
| `winccClassicImport.lmTools.autoConfirmExports` | `false` | Copilot exports without asking |
| `winccClassicImport.mcp.enabled` | `true` | localhost MCP server |
| `winccClassicImport.cli.enabled` | `false` | localhost CLI bridge (PRO) |
| `winccClassicImport.showImportExportDetails` | `false` | Log Details (Connection view): the file of every imported / exported object, every detail line and the diagnostics of the host; off = one short line per object |
| `winccClassicImport.screenOutline` | `true` | fast read of screens: `<screen>.outline.json` with every import |
| `winccClassicImport.checkBeforeExport` | `true` | check a screen XML / C source before its export; errors stop it |

## Privacy and licensing

The extension sends no telemetry and no project data. What the license
functions send, and when, is described in the Privacy Policy (`PRIVACY.md`);
the license terms are in the End User License Agreement (`LICENSE.md`), the
terms of sale in `TERMS.md`. The three ship with the extension and the license
panel opens them; how to report a vulnerability is in `SECURITY.md` in the
extension folder.

### Siemens licenses (your responsibility)

The extension contains no Siemens software and no Siemens license. It works with the WinCC installation on your
computer and uses:

- the automation of the Graphics Designer (screens, faceplate instances, the check of C scripts) and HMIGO (tags,
  alarms, texts, Tag Logging);
- the C programming interfaces of **WinCC/ODK (Open Development Kit)** that come with WinCC — the data manager
  (projects, connections, structure types), Alarm Logging (message classes, groups), the User Administrator and Global
  Script;
- the files of the WinCC project itself (screens and faceplate types are read and, for faceplate types, written
  directly in the project folder).

**You are responsible for holding every license Siemens AG requires for this use** on each computer the extension
runs on — in particular a WinCC license that allows configuring (RC), the licenses of the WinCC options your project
uses and, where Siemens AG requires one for using the ODK programming interfaces, a **WinCC/ODK** license (Siemens
article 6AV6371-…) — and for complying with the Siemens license conditions. Check with Siemens or your Siemens
partner before you buy PRO; the free trial lets you test the extension with your installation first. CMsoft does
not sell, grant or check Siemens licenses.

SIMATIC and WinCC are trademarks of Siemens AG. This extension is not affiliated with or endorsed by Siemens AG;
*for WinCC classic* in the name *CMsoft Import for WinCC classic* only states which software the extension works with.
