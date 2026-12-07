## WinCC Classic Import

SIMATIC WinCC V8.1 (classic) projects are imported into `WinccImport/` and exported back with the **WinCC Classic Import** VS Code
extension. Read before working with these files:

- [.github/instructions/wincc-classic-import.instructions.md](.github/instructions/wincc-classic-import.instructions.md) — the workflow,
  the `wincc_*` tools and the rules;
- [.github/instructions/wincc-classic-import-cli.instructions.md](.github/instructions/wincc-classic-import-cli.instructions.md) — the
  MCP server (`.wincc/mcp.json`) and the CLI bridge for scripts and agents.

Conventions:

- Do not edit what the extension regenerates (its cache, the state files in `.wincc/`).
- Keep changes scoped to the requested objects; after an export to WinCC always compile and read
  the problems.
- Never bypass a confirmation dialog.
