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


def check_gemini(root):
    shared = {
        "url": ENDPOINT,
        "type": "http",
        "excludeTools": ["syncsocials_upload_media_from_local_file"],
    }
    callback = "http://localhost:33423/oauth/callback"
    server = {
        **shared,
        "oauth": {"enabled": True, "redirectUri": callback, "scopes": ["openid", "email"]},
    }
    default = json.loads((root / "gemini-extension.json").read_text())
    if default["name"] != "sync-socials-agent" or default["mcpServers"] != {"sync-socials": server}:
        raise ValueError("Gemini: check the public client, HTTP endpoint and exact redirect")
    if "settings" in default or "SYNC_SOCIALS_API_KEY" in json.dumps(default):
        raise ValueError("Gemini: the default extension must not prompt for a key")

    package = root / "plugins/gemini-api-key"
    fallback = json.loads((package / "gemini-extension.json").read_text())
    key_server = {**shared, "headers": {"Authorization": "Bearer ${SYNC_SOCIALS_API_KEY}"}}
    if fallback["name"] != "sync-socials-key" or fallback["mcpServers"] != {"sync-socials-key": key_server}:
        raise ValueError("Gemini: keep the key fallback separate from the browser connection")
    setting, = fallback["settings"]
    if setting["envVar"] != "SYNC_SOCIALS_API_KEY" or setting["sensitive"] is not True:
        raise ValueError("Gemini: workspace keys must use a sensitive setting")
    for manifest, folder in ((default, root), (fallback, package)):
        context = (folder / manifest["contextFileName"]).read_text()
        for tool in ("syncsocials_get_workspace", "syncsocials_create_content_draft", "syncsocials_get_post"):
            if tool not in context:
                raise ValueError(f"Gemini: missing first-draft tool {tool}")
    guide = (root / "docs/gemini-setup.md").read_text()
    if callback not in guide or "/mcp auth sync-socials" not in guide:
        raise ValueError("Gemini: setup guide must match the current OAuth callback and command")


def check_cli_oauth(root):
    check_gemini(root)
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
    print("Cursor, Grok Build and Gemini CLI browser sign-in and Gemini key fallback verified")
