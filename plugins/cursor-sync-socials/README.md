# Sync Socials for Cursor and Grok Bot

Manage your social content from your agent: save drafts, import existing media,
check the queue, edit posts, and schedule or publish to connected accounts.
This package uses the Cursor plugin format shared by the Cursor marketplace and
Grok Bot's plugin interface. Public listing requires Cursor review; this source
package alone is not a marketplace approval.

**Using Cursor CLI?** [Install from GitHub and save your first draft](https://github.com/DamianoTobasco/sync-socials-agent/blob/main/docs/cli-setup.md#cursor-cli).
The terminal reads the workspace key when you start the client. Use `/mcp`
inside Cursor to check the plugin connection.

## Connect through the Cursor dashboard

1. Create or sign in to your [Sync Socials workspace](https://app.sync-socials.com).
   Workspace API keys require an active trial or paid plan.
2. Use your workspace API key from Sync Socials settings. Growth supports one
   active key and Agency allows three. Replacing a key affects all clients using it.
3. If the plugin is installed through your organization, open **Plugins → Configure** in Cursor's
   dashboard and set `SYNC_SOCIALS_API_KEY`. For a team installation, an admin
   may need to configure or approve it. Keep the key out of chat and source control.
4. Ask the agent to read your Sync Socials workspace and confirm its name.

The key grants read/write access across the selected workspace, including its
publishing tools. It is not limited to drafts and has no automatic expiration.
Use a separate workspace for testing and revoke the key in Sync Socials to
disconnect. Each customer uses their own key; no credentials ship in this repo.
The MCP endpoint is `https://app.sync-socials.com/api/mcp` (Streamable HTTP).

## Grok Bot custom connection

If you have access to [custom connectors](https://docs.grok.com/grok-bot/mcp),
open Connect apps and add a Remote HTTPS connector. Use the endpoint above
and configure the Authorization header in the private connection settings
with the word Bearer, a space and your own workspace key. Never paste the key
into the conversation. Check the name of the returned workspace before writing.
The public marketplace application and this manual setup are separate. An
authenticated Sync Socials test in Grok Bot is still unverified.

## Try your first draft

> Read my Sync Socials workspace, then save an untargeted draft titled
> "Getting started" with the caption "Our first post is coming soon."
> Return its draft ID and status. Do not schedule or publish it.

No social account or AI provider is required for this draft workflow. Connect
social accounts inside Sync Socials when you are ready to publish. Supported
destinations include TikTok, Facebook Pages, linked Instagram professional
accounts, YouTube, LinkedIn personal profiles, Threads, Bluesky, Telegram,
Discord, and Slack. X is available on active paid Growth, excluding trials and
unpaid review access. Read workspace `xUsage` and `postingCapabilities`, then
each selected connection's capabilities. Separate workspace/account attempt and
usage limits apply; see the bundled [X
workflow](skills/social-publishing/SKILL.md#x-publishing).

Other prompts:

- Show my scheduled posts for this week.
- Save three launch captions as drafts for review.
- Move the selected scheduled post to Friday at 9am in my workspace timezone.
- Make a Big Number template video from this stat and save it as a draft.

Content Machine template videos (Night Cam, Blueprint, Big Number) are animated
vertical videos that Sync Socials draws from a script you approve, with no
footage and no AI media model; rendering needs the trial or a paid plan.

When you request campaign concepts, Sync Socials sends your brief and brand
context to OpenAI or Anthropic, depending on your workspace configuration.
That provider writes the concepts and uses your workspace's AI allowance.
Video assembly uses existing footage, text and music.

For a local upload you request, the agent sends the file name, type and size,
then uploads the selected file to Sync Socials over HTTPS using a single-use
token. If your client cannot keep the token private, use the media library or
provide a usable HTTPS media URL.

## Development and review

The repository's `.cursor-plugin/marketplace.json` points to this package.
The manifest declares the API-key variable used by `mcp.json`; public source
contains only its placeholder. There are no install scripts, hooks, background
routines, or bundled executables. Follow the
[Cursor local plugin instructions](https://cursor.com/docs/plugins) to test a
copy before marketplace installation. A Cursor CLI test does not confirm
installation in the desktop editor or Grok Bot.

## Support and policies

- [Setup and service information](https://sync-socials.com/ai-social-media-agent.html)
- [Privacy](https://app.sync-socials.com/privacy) · [Terms](https://app.sync-socials.com/terms)
- Support: contact@sync-socials.com
- Maintained by Evolve AI LLC. Plugin source: MIT; hosted service access has its
  own plan and usage terms.
