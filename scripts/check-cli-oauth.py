"""Check the CLI packages before releasing a change to browser sign-in."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://app.sync-socials.com/api/mcp"
# Keep Grok's loopback port in sync with the server's exact OAuth callback.
CONNECTIONS = {
    "cursor": ("mcp.json", {"url": ENDPOINT}),
    "grok": (".mcp.json", {"type": "http", "url": ENDPOINT, "oauth": {"callbackPort": 33422}}),
}


def check_cli_oauth(root):
    for client, (filename, server) in CONNECTIONS.items():
        package = root / "plugins" / f"{client}-sync-socials"
        manifest = json.loads((package / f".{client}-plugin/plugin.json").read_text())
        mcp_source = manifest.get("mcpServers", filename if client == "grok" else None)
        if "variables" in manifest or mcp_source != filename:
            raise ValueError(f"{client}: remove key prompts and use {filename}")
        connection = json.loads((package / filename).read_text())
        if connection != {"mcpServers": {"sync-socials": server}}:
            raise ValueError(f"{client}: check the OAuth endpoint, callback and absence of headers")
        skill = (package / "skills/social-publishing/SKILL.md").read_text()
        for tool in ("syncsocials_get_workspace", "syncsocials_create_content_draft", "syncsocials_get_post"):
            if tool not in skill:
                raise ValueError(f"{client}: missing first-draft tool {tool}")
        if "SYNC_SOCIALS_API_KEY" in skill or "SYNC_SOCIALS_API_KEY" in (package / "README.md").read_text():
            raise ValueError(f"{client}: plugin setup must not ask for a workspace key")


if __name__ == "__main__":
    check_cli_oauth(ROOT)
    print("Cursor and Grok Build browser sign-in configuration verified")
