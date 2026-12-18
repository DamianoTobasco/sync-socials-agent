# Save your first draft with Cursor CLI or Grok Build

Start in a private, trusted project. Choose the section that matches the
command you run in your terminal. We tested both 0.1.3 plugins on macOS
using `cursor-agent` (2026.12.15-99da7c2) and `grok` (Grok Build 2.0.25).
These GitHub installs work while marketplace review is pending. Each
client has its own usage limits, separate from your Sync Socials plan.

Open [Settings → API keys](https://app.sync-socials.com/app/settings#api) as
the Sync Socials workspace owner. Check the workspace name before copying a key.
API access requires an active trial or paid plan. Growth supports one active
key and Agency supports three. Replacing or revoking a key disconnects any
other clients that use it.

The key grants workspace reads and writes, including publishing. Use only a
client and project you trust. Keep the key out of chats, repositories and
screenshots. The macOS and Linux examples below prompt privately for the key.
The client and its child processes can use it until you exit. The key itself
remains valid until revoked.

## Cursor CLI

1. Sign in and register the Sync Socials source in a terminal.

   ```bash
   cursor-agent login
   cursor-agent plugin marketplace add https://github.com/DamianoTobasco/sync-socials-agent
   cursor-agent
   ```

2. Enter `/plugins`, open **Marketplace** and search for `sync-socials`.
   Select **Sync Socials** from the **sync-socials** marketplace. Check for
   one publishing skill and one MCP server. Choose project scope in your
   private test project, then exit the client.
3. In the same folder, start a fresh session with your workspace key.

   ```bash
   bash -c 'read -r -s -p "Sync Socials API key: " SYNC_SOCIALS_API_KEY || exit 1; printf "\n"; test -n "$SYNC_SOCIALS_API_KEY" || exit 1; export SYNC_SOCIALS_API_KEY; exec cursor-agent'
   ```

4. Enter `/mcp` in the interactive client and open **Sync-socials (plugin)**.
   Look for **enabled** and **18 tools**. The standalone `cursor-agent mcp list`
   can show no servers even when the plugin works. If you see **requires auth**,
   exit and repeat step 3 with a current key. Avoid adding a duplicate server.

## Grok Build CLI

1. Sign in through your browser with `grok login --oauth`. Review the
   [plugin source](../plugins/grok-sync-socials) before granting trust.
   Install it once from the terminal.

   ```bash
   grok plugin install 'DamianoTobasco/sync-socials-agent#plugins/grok-sync-socials' --trust
   grok plugin details sync-socials
   ```

2. Run the connection check and start Grok with its default permission
   prompts so you can review the draft before it is saved.

   ```bash
   bash -c 'read -r -s -p "Sync Socials API key: " SYNC_SOCIALS_API_KEY || exit 1; printf "\n"; test -n "$SYNC_SOCIALS_API_KEY" || exit 1; export SYNC_SOCIALS_API_KEY; grok mcp doctor sync-socials && exec grok --permission-mode default'
   ```

3. Look for a successful handshake and **18 tools**. The standalone
   `grok mcp list` can omit plugin servers. If the check fails, confirm the
   workspace has API access and try a fresh session with a current key.
   Grok account sign-in is separate from authenticating the workspace.

## Save and verify

First ask the client to read your Sync Socials workspace and show its name.
If the name is wrong, stop and reconnect with the intended workspace key.
Then try this prompt.

> Save one text draft titled “Weekend hours” with the caption “Our café is
> open Saturday from 8 to 2.” Leave tags, media and destinations empty.
> Read it back and confirm its status. Do not schedule or publish.

For this test, approve the workspace read, draft creation and post read
one at a time. In Grok, choose **Yes** for each specific request.
Look for **draft**, no destinations and no scheduled time. Open
[Drafts](https://app.sync-socials.com/app/drafts) in the same workspace to
review it. If a write times out, check Drafts before trying again.
