"""Check publisher identities independently from the public support address."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SUPPORT = "contact@sync-socials.com"
# The October Cursor application used the publisher's Gmail address.
CURSOR_PUBLISHER = "contactsyncsocials@gmail.com"


def check_contacts(root):
    catalog = json.loads((root / ".cursor-plugin/marketplace.json").read_text())
    entry = next(p for p in catalog["plugins"] if p["name"] == "sync-socials")
    if entry["source"] != "plugins/cursor-sync-socials":
        raise ValueError("Cursor catalog points at a different package")
    if catalog["owner"]["email"] != CURSOR_PUBLISHER:
        raise ValueError("Cursor owner differs from the publisher application")

    # Grok Build has its own submission. Its maintainer address is the support mailbox.
    for client, address in [("cursor", CURSOR_PUBLISHER), ("grok", SUPPORT)]:
        package = root / "plugins" / f"{client}-sync-socials"
        manifest = json.loads((package / f".{client}-plugin/plugin.json").read_text())
        if manifest["name"] != "sync-socials" or manifest["author"]["email"] != address:
            raise ValueError(f"Check the {client} author against its marketplace submission")
        if client == "cursor" and manifest["version"] != catalog["metadata"]["version"]:
            raise ValueError("Cursor catalog and package versions differ")
        if SUPPORT not in (package / "README.md").read_text():
            raise ValueError(f"Check the support contact in the {client} README")


if __name__ == "__main__":
    check_contacts(ROOT)
    print("Cursor and Grok Build contacts verified")
