<!-- cmsoft:managed wincc-classic-import - Prepare Workspace of WinCC Classic Import updates this file; delete this line to keep your own version -->
# CLI Example — WinCC Classic Import

`wincc_cli_example.py` is a minimal Python client for the CLI bridge of WinCC Classic Import.

## Requirements

- Python 3.8+ and a PRO license of WinCC Classic Import.
- The CLI bridge enabled in VS Code (`winccClassicImport.cli.enabled` or *Toggle CLI Bridge*).

## What it does

1. Reads the port and token from `.wincc/cli.json` in the workspace.
2. Calls `current_project` — the connection and the selected project.
3. Calls `list_devices` — the components (the editors of WinCC Explorer: Tag Management, Graphics Designer ...).
4. Calls `list_items` for `Graphics Designer` — its screens and faceplate types with the folders they are in.

## Usage

```powershell
python Tools/wincc_cli_example.py
```

## Safety

- The bridge binds only to `127.0.0.1`; read `.wincc/cli.json` at runtime — never hard-code the token.
- Do not commit `.wincc/`.
