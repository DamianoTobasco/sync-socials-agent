# Save your first Sync Socials draft in Gemini CLI

With extension **1.1.0**, sign in through your browser and save a caption
for free. You can start without a Sync Socials API key, credit card, trial,
AI provider key or connected social account.

This guide covers the [Gemini CLI extension](https://geminicli.com/extensions/)
by DamianoTobasco. Google manages Gemini CLI access and usage separately.
The consumer Gemini app and Google Search have their own review process.

## Install or update

Install [Gemini CLI](https://geminicli.com/docs/get-started/installation/)
and complete its normal sign-in. Use a local terminal on the computer where
you will open the browser. Run the install command in your shell.

```bash
gemini extensions install https://github.com/DamianoTobasco/sync-socials-agent
```

Already installed 1.0.3 or earlier? Use this command instead to switch to
browser sign-in. If you rely on a shared workspace key, see the
[key option](#optional-workspace-key) before updating.

```bash
gemini extensions update sync-socials-agent
```

Review the requested permissions and restart Gemini CLI. Check
`/extensions list` for **sync-socials-agent 1.1.0** or newer. Keep only
one Sync Socials server active. A manual entry in Gemini's settings can
override the extension.

## Sign in to Sync Socials

1. In Gemini CLI, open `/mcp`. If the server needs authorization, enter
   `/mcp auth sync-socials` and keep the terminal open.
2. Only continue if you just started this connection on the same computer.
   Sign in or create a free workspace as the owner. Check your email,
   workspace, permissions and local return address. The extension uses
   `http://localhost:33423/oauth/callback`. The local address alone cannot
   identify the program listening there. Close any unexpected request.
3. Choose **Allow access** if everything matches. Return to Gemini CLI and
   check the connection in `/mcp`. Your social accounts can stay disconnected.

The [extension manifest](../gemini-extension.json) connects to
`https://app.sync-socials.com/api/mcp` over Streamable HTTP. Gemini CLI
handles [OAuth discovery and the browser callback](https://geminicli.com/docs/tools/mcp-server/#oauth-support-for-remote-mcp-servers).

## Verify the workspace and save a draft

Start with a read-only check.

> Use Sync Socials to show my workspace name, timezone and connected social
> accounts. Do not make any changes.

If the workspace is correct, try this prompt.

> Save one text draft in Sync Socials titled “Weekend hours” with the caption
> “Our café is open Saturday from 8 to 2.” Leave hashtags, media and social
> accounts empty. Read it back and show me the draft link and status.
> Do not schedule or publish it.

Review any tool requests. Look for **draft**, zero destinations and no
scheduled time. Open the returned link using the same Sync Socials account
or find the caption in [Drafts](https://app.sync-socials.com/app/drafts).
If a save times out, check Drafts before retrying.

When you are ready, open the draft and [connect a destination](https://app.sync-socials.com/app/connections).
Scheduling, publishing and video production require an eligible trial or paid
plan. Publishing to X requires active paid Growth after the trial and has
[separate limits](../skills/sync-socials-agent/SKILL.md#x-publishing).

Optional campaign concepts send your brief and relevant brand context to
OpenAI or Anthropic through the provider configured for your workspace.
That uses your provider allowance. Saving supplied text skips this service.
For media, choose an existing asset or upload to the Sync Socials library.
Only approve direct uploads for the intended file and destination.

## Connection help

- **Asked for a workspace API key?** Check the installed version, restart
  after updating and check for a duplicate server in Gemini settings.
- **Browser stuck?** Keep Gemini CLI running on the same computer as the
  browser. Finish or cancel another sign-in using port 33423. A custom
  `OAUTH_CALLBACK_PORT` can override the extension's port. Start a local
  session without that override and retry `/mcp auth sync-socials`. A remote
  terminal or cloud workstation may route the callback to a different machine.
- **Wrong workspace?** Stop before saving. In [Settings → Connected agents](https://app.sync-socials.com/app/settings#agents),
  disconnect the matching local assistant and sign in again with the intended
  owner. Never send another person your authorization URL, codes or tokens.
- **Removing access?** Disconnect the grant in Sync Socials. To remove the
  local extension, run `gemini extensions uninstall sync-socials-agent`.
  Disconnecting leaves existing scheduled posts in place.

## Optional workspace key

If you already use an API key, your existing Sync Socials key remains valid
under its current plan and permissions. The main extension uses browser
sign-in from 1.1.0. It does not need or revoke your old key.

A separate [key-based extension](../plugins/gemini-api-key/gemini-extension.json)
is available for clients that require this setup. Keys need an eligible trial
or paid plan. Growth includes one active key and Agency includes three. Each
key grants workspace-wide read and write access, including publishing, and
has no automatic expiry. Replacing or revoking a shared key affects other clients.

1. If installed, disable the main extension with
   `gemini extensions disable sync-socials-agent`. Avoid duplicate connections.
2. In a fresh directory, download the repository, review the key extension
   and install just that folder.

   ```bash
   git clone --depth 1 https://github.com/DamianoTobasco/sync-socials-agent.git
   gemini extensions install ./sync-socials-agent/plugins/gemini-api-key
   ```

3. At the **Sync Socials API key** prompt, enter the key without the Bearer
   prefix. To configure it later, use `gemini extensions config sync-socials-key`.
   Gemini CLI uses its [sensitive setting](https://geminicli.com/docs/extensions/reference/)
   for this value. If secure storage fails, resolve that first. Keep keys
   out of chat, source files and shell commands.
4. Restart Gemini CLI. Check for **sync-socials-key** in `/mcp` and verify the
   workspace before saving. To switch back, disable this extension with
   `gemini extensions disable sync-socials-key`, enable the main extension with
   `gemini extensions enable sync-socials-agent` and restart.
