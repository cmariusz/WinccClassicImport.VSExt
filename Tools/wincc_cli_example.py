#!/usr/bin/env python3
# cmsoft:managed wincc-classic-import - Prepare Workspace of WinCC Classic Import updates this file; delete this line to keep your own version
"""Minimal example client for the CLI bridge of WinCC Classic Import."""

import json
import pathlib
import urllib.request
from typing import Optional


def read_state(workspace: pathlib.Path) -> dict:
    state_path = workspace / ".wincc" / "cli.json"
    if not state_path.exists():
        raise SystemExit(f"{state_path} not found - enable the CLI bridge (winccClassicImport.cli.enabled) in VS Code.")
    with state_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def api_call(state: dict, command: str, args: Optional[dict] = None) -> dict:
    url = f"http://{state['host']}:{state['port']}/api"
    payload = json.dumps({"command": command, "args": args or {}}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {state['token']}"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    # Adjust if your workspace is elsewhere.
    workspace = pathlib.Path(__file__).resolve().parent.parent
    state = read_state(workspace)

    print("Current project:")
    print(json.dumps(api_call(state, "current_project"), indent=2))

    print("\nComponents (the editors of WinCC Explorer):")
    print(json.dumps(api_call(state, "list_devices"), indent=2))

    print("\nScreens and faceplate types of the Graphics Designer (groupPath = its folder):")
    print(json.dumps(api_call(state, "list_items", {"device": "Graphics Designer"}), indent=2))


if __name__ == "__main__":
    main()
