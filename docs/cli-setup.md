# Save a free draft with Cursor CLI or Grok Build

Use the Sync Socials **0.1.4** plugin in a trusted local project. The workspace
owner signs in through a browser. A new Sync Socials workspace can save a text
draft without an API key, card, trial or connected social account. Cursor and
Grok have their own account and usage requirements.

Choose the instructions for your terminal command, then [approve the connection](#connect-your-workspace).

## Cursor CLI

1. Sign in to Cursor and add the Sync Socials marketplace from GitHub.

   ```bash
   cursor-agent login
   cursor-agent plugin marketplace add https://github.com/DamianoTobasco/sync-socials-agent
   cursor-agent
   ```

2. Enter `/plugins`, open **Marketplace** and search for `sync-socials`.
   Install **Sync Socials** from **sync-socials** for this project. You should
   see one publishing skill and one MCP server.
3. In the same project, enter `/mcp` and open **Sync-socials (plugin)**.
   If the plugin does not appear yet, close and reopen Cursor CLI. Choose
   **Login** under **Manage Server**. Keep the terminal open while you
   [connect your workspace](#connect-your-workspace). After sign-in, allow a
   few seconds for the tool list to load. Look for **enabled** and **18 tools**.

### Upgrading Cursor from 0.1.3

An earlier GitHub install can stay pinned to the API-key version even when
the marketplace preview shows the new sign-in instructions. A symptom is
**401 after successful authentication**. Check the installed description in
`/plugins` and the saved source with `cursor-agent plugin marketplace list --format json`.
A `gitRef` starting with `3074bf2` is the older build.

If you added this GitHub marketplace yourself, close Cursor CLI and refresh
only the Sync Socials source from your terminal.

```bash
cursor-agent plugin marketplace remove sync-socials
cursor-agent plugin marketplace add https://github.com/DamianoTobasco/sync-socials-agent
cursor-agent
```

Open `/plugins` in the same project. Install Sync Socials if it is missing.
The current description starts with “Sign in to save a free social media
draft”. Check `/mcp` again. If your team manages the marketplace, ask its
administrator to refresh the source. Leave existing workspace keys alone.

## Grok Build CLI

1. Sign in to Grok with `grok login --oauth`. Review the
   [plugin source](../plugins/grok-sync-socials) before granting trust.
2. Install once and start Grok with permission prompts enabled.

   ```bash
   grok plugin install 'DamianoTobasco/sync-socials-agent#plugins/grok-sync-socials' --trust
   grok plugin details sync-socials
   grok --permission-mode default
   ```

3. Enter `/mcps`. Highlight **Plugin: sync-socials**, press **Enter** to
   expand it, then press **↓** to select **sync-socials [needs sign-in]**.
   Press lowercase `i` on that row to open the browser. Leave Grok running.

## Connect your workspace

1. In the browser on this computer, sign in to Sync Socials or create an
   account with Google or email. If asked to verify your email, use the same
   browser.
2. On **Connect your local assistant**, check the account, workspace and
   permissions. Cursor returns to `localhost:8787` and Grok Build to
   `127.0.0.1:33422`. Sync Socials cannot verify which app is listening on
   this address. Continue only if you just started this request yourself.
   The connection permits workspace reads and writes, including scheduling
   and publishing when eligible.
3. Choose **Copy prompt** if you want a sample caption. Choose **Allow access**
   and return to the terminal. If you've already approved access, you may see
   **Continue on this computer** instead. Signing in does not start a trial
   or create a post.

## Save and verify

Ask the agent which Sync Socials workspace is connected. If the name is right,
paste the prompt you copied or try this one.

> Save one text draft in Sync Socials titled “Weekend hours” with the caption
> “Our café is open Saturday from 8 to 2.” Leave hashtags, media and social
> accounts empty. Read it back and show the draft link and status.
> Do not schedule or publish.

Approve the workspace read, draft creation and post read individually if
asked. Look for **draft**, no destinations and no scheduled time. Follow the
returned link or open [Drafts](https://app.sync-socials.com/app/drafts) in the
same workspace. If the save times out, check Drafts before trying again.

When ready, open the saved draft and [connect a social account](https://app.sync-socials.com/app/connections).
Scheduling and publishing require an active trial or paid plan. X requires
paid Growth after the trial.

## Connection help

- **Asked for a key?** Check for an older plugin or a manually configured MCP
  server. Update the plugin to 0.1.4 and enable only one Sync Socials
  connection. Grok can also import MCP settings from Claude and Cursor.
  You can keep an existing [manual API-key integration](../README.md#connect-the-mcp-server)
  instead. Revoking a key breaks other integrations that use it.
- **No tools?** Check the plugin in `/mcp` or `/mcps`. Standalone commands like
  `cursor-agent mcp list` or `grok mcp list` can omit plugin servers. If sign-in
  expired, begin again from the plugin. Keep passwords, authorization links,
  codes and tokens out of chat and project files.
- **Browser can’t return to the terminal?** Use a browser on the computer
  running the CLI. Keep the client open for the local callback. If another
  sign-in is running, finish or cancel it before restarting this one.
- **Wrong workspace?** Stop before saving. In
  [Settings → Connected agents](https://app.sync-socials.com/app/settings#agents),
  disconnect the matching assistant. Start again with the intended owner.
  Disconnecting blocks future access and leaves existing scheduled posts in place.
