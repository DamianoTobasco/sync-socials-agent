# Sync Socials for Claude

Create, schedule, and publish social posts from Claude through your Sync Socials
workspace. This plugin bundles the hosted Sync Socials connector and one
publishing skill. It works with Claude apps, Cowork, and Claude Code.

[Plugin page](https://claude.ai/plugins/id/f091ce5c-7b5a-4d77-9f15-30495acd504a%40anthropic-plugin-directory) ·
[Setup guide](https://sync-socials.com/claude.html)

## What you can do

- Inspect your workspace, connected social accounts, media library, and queue.
- Save caption ideas as drafts without choosing an account.
- Create or edit posts using existing images and videos.
- Make Content Machine template videos (Night Cam, Blueprint, Big Number) from
  a script you approve. Sync Socials draws them in your brand's name and accent
  colour, with no footage and no AI media model.
- Turn a business brief into campaign concepts, and assemble vertical videos
  from your own footage, text, and an existing soundtrack.
- Upload images and videos from your computer when Claude can run commands
  there, as in Claude Code or Cowork.
- Schedule, add to your queue, or publish selected posts when you explicitly
  request it.
- Check results or cancel a selected scheduled post before publication.

The skill defaults to drafts. It preserves post fields you did not ask to change
and verifies write results before reporting success. Available destinations and
allowances depend on your workspace and connected accounts.

## Destinations

Facebook Pages, Instagram professional accounts linked to a Facebook Page,
Threads, TikTok, YouTube, LinkedIn personal profiles, Bluesky, X, Telegram,
Discord, and Slack. Connect each destination in
[Sync Socials Connections](https://app.sync-socials.com/app/connections) and
grant publishing access; connecting Claude does not connect social accounts.

Instagram requires a business or creator account and image or video content.
Personal Facebook profiles and personal Instagram accounts cannot be publishing
destinations. TikTok needs your privacy level and posting consent before
scheduling or publishing. X is available on active paid Growth; trials and
unpaid review access exclude it.

Text concepts require an AI provider configured in your workspace and use its
allowance. This connector does not generate images, footage, speech, or music
through AI models.

## Connection requirements

You need a Sync Socials account, and the workspace owner approves the
connection. A free account can connect, read the workspace, and save drafts.
Scheduling, publishing, concepts, template videos, and video production need
the 7-day trial or a paid plan.

The plugin declares the remote HTTPS endpoint
`https://app.sync-socials.com/api/mcp`. It contains no credentials and does not
authenticate an account merely by being installed. In Claude apps and Cowork,
connect Sync Socials from the plugin's **Connectors** tab and complete the
sign-in and workspace-consent flow. On Team and Enterprise plans, an Owner may
first need to add the connector for the organization.

In Claude Code, connect Sync Socials in your Claude account first; Claude Code
signed in with that account loads the connector in a new session, and the
plugin's skill uses its tools. Claude Code's own sign-in to the plugin's server
URL is not supported.

Sign-in uses the OAuth authorization-code flow with PKCE and no client secret.
Never paste a client secret, access token, or social password into chat.

## Data and behavior

The bundle contains Markdown, JSON, a PNG brand icon, and its license. It starts
no local process, installs no dependencies, and changes no Claude permissions.
The declared MCP connection sends tool requests to Sync Socials over HTTPS after
you connect your account.

Depending on your request, tool inputs can include captions, business briefs,
website or media URLs, media and post IDs, selected account IDs, schedules, and
privacy choices. To upload a file from your computer, Claude sends its name,
type, and size, then runs one `curl` command, written out in the bundled skill,
that sends only the file you named to Sync Socials over HTTPS with a one-time
upload token. Sync Socials stores drafts and schedules, imports requested media,
and sends approved posts to the social services you select. Concept requests can
fetch a website you supply and use your workspace's configured AI provider. The
[Sync Socials privacy policy](https://app.sync-socials.com/privacy) applies.

## Changes in 0.2.6

- Template videos: guidance for the two Content Machine tools.
- Queue: add a post to the next free slot in your posting schedule.
- Uploads: the upload command is now written out in the skill; values returned
  by the connector are used only as the address and the token.
- Free accounts can connect; the earlier API-access requirement is removed.
- Contact address is now contact@sync-socials.com.

## Source

This plugin lives at [`plugins/claude-sync-socials`](https://github.com/DamianoTobasco/sync-socials-agent/tree/main/plugins/claude-sync-socials)
in the public [Sync Socials Agent repository](https://github.com/DamianoTobasco/sync-socials-agent).
The repository's root agent-neutral skill and API-key setup are separate from
this Claude OAuth bundle.

To reproduce the six-file ZIP from the repository root, run:

```bash
python3 scripts/build-claude-plugin.py /tmp/sync-socials-claude.zip
```

The builder checks the manifest, the credential-free connector declaration, and
the skill's tool names, then prints the archive SHA-256.

## License and support

MIT, copyright 2026 Damiano Tobasco. See [LICENSE](LICENSE).

Sync Socials is operated by Evolve AI LLC. Product:
[Sync Socials](https://sync-socials.com). Documentation:
[Claude setup guide](https://sync-socials.com/claude.html). Support:
[contact@sync-socials.com](mailto:contact@sync-socials.com).
