# Sync Socials for Grok Build

Sign in through your browser to save a free text draft. A new Sync Socials
workspace needs no API key, card, trial or social account for this.
The plugin contains one publishing skill and a hosted MCP connection. It also
supports media, post edits, scheduling and publishing to connected destinations.

## Connect your workspace

1. [Install Sync Socials 0.1.4 from GitHub](https://github.com/DamianoTobasco/sync-socials-agent/blob/main/docs/cli-setup.md#grok-build-cli).
2. Enter `/mcps`. Highlight **Plugin: sync-socials**, press **Enter** to
   expand it, then press **↓** to select **sync-socials [needs sign-in]**.
   Press lowercase `i` on that row to open the browser. Leave Grok running.
   Sign in as the Sync Socials owner or create an account with Google or email.
3. Check the account, workspace and permissions. **Local assistant** means
   the app's identity is unverified. Choose **Allow access** only for a
   request you just started on this computer in a client you trust.
4. Return to Grok and ask which Sync Socials workspace is connected. Check
   the name before saving anything.

Grok can also load MCP configurations from Claude and Cursor. Use just one
active Sync Socials connection. If you prefer an existing manual API-key
integration, keep it separate from this plugin. Never paste login links,
tokens or keys into chat or project files.

## Create your first draft

> Save one text draft in Sync Socials titled “Weekend hours” with the caption
> “Our café is open Saturday from 8 to 2.” Leave hashtags, media and social
> accounts empty. Read it back and show the draft link and status.
> Do not schedule or publish.

Open the saved link or [Drafts](https://app.sync-socials.com/app/drafts)
to review it. Add destinations in
[Connections](https://app.sync-socials.com/app/connections) when ready.
Scheduling, publishing, campaign concepts and video production require
an active trial or paid plan.

Supported destinations depend on the accounts and capabilities returned by the
service. Facebook targets Pages; Instagram requires a professional account
linked to a Facebook Page. TikTok, YouTube, LinkedIn personal profiles, Threads,
Bluesky, Telegram, Discord, and Slack are also available. X is available on
active paid Growth, excluding trials and unpaid review access. Read workspace
`xUsage` and `postingCapabilities`, then the selected connection's capabilities.
Separate workspace/account attempt and usage limits apply; see the bundled [X
workflow](skills/social-publishing/SKILL.md#x-publishing). Follow the existing
[marketplace request](https://github.com/xai-org/plugin-marketplace/pull/1309)
for the package version under review.

The skill defaults to drafts. Scheduling, publishing, and deletion follow your
explicit requests and selected content/accounts. Queued or processing results
are reported as pending until a subsequent status read confirms completion.

## Media, generation, and access

- Reuse workspace media or import a user-provided HTTPS media URL. A path on the
  Grok user's computer is not a path on the hosted Sync Socials server, so the
  skill uploads a local image or video from Grok Build's shell with
  `syncsocials_create_media_upload`, one `curl` PUT, and
  `syncsocials_complete_media_upload`. If a shell cannot accept the token
  privately, use the Sync Socials media library instead. Any advertised
  server-local import tool is limited to the server's allowed roots and is not a
  client-device upload mechanism.
- If you request campaign concepts, Sync Socials sends your brief and brand
  context to OpenAI or Anthropic, depending on your workspace configuration.
  That provider writes the concepts and uses its own allowance. Grok access
  does not supply those provider credits.
  `syncsocials_produce_viral_video` supports `library` and `remix` assembly using
  existing footage, text overlays, and an existing soundtrack. That tool does
  not generate images, footage, speech, or music through AI models and uses the
  workspace's production allowance.
- Content Machine template videos (Night Cam, Blueprint, Big Number) are
  animated vertical videos that Sync Socials draws from a script you approve,
  using `syncsocials_get_content_templates` and
  `syncsocials_render_content_template`. They need no footage and no AI media
  model; rendering uses the production allowance and needs the trial or a paid
  plan.
- Your approval grants reads and writes in one workspace, including publishing
  and deletion when eligible. Disconnect in [Settings → Connected agents](https://app.sync-socials.com/app/settings#agents).
  Scheduled posts remain queued until you cancel them.
- Normal plan, request, mutation, upload, and rate limits apply. Read current
  allowances with `syncsocials_get_workspace`; stop on quota or access errors.

## Data and network access

The plugin's MCP connection sends authenticated tool requests only to
`https://app.sync-socials.com/api/mcp`. It does not collect telemetry or scan local
files. Inputs may include captions, business briefs, supplied website/media URLs,
post and media IDs, account selections, schedules, and privacy choices. To
upload a file you ask for, Grok sends its name, type, and size, then runs one
`curl` command that sends only that file to Sync Socials over HTTPS with a
one-time upload token.

The hosted service stores requested drafts and schedules, imports requested
media, and sends approved posts to selected social platforms. Text-concept
requests can use a supplied website and the workspace's configured AI provider.
Video assembly uses existing assets. These are service-side actions initiated by the selected tools, not
additional local plugin processes. See [Privacy](https://app.sync-socials.com/privacy)
and [Terms](https://app.sync-socials.com/terms).

## Validation and distribution

From the repository root, with Grok Build installed:

```bash
grok plugin validate ./plugins/grok-sync-socials
```

To check a signed-in installation, verify the workspace name, save a text
draft and read back its status. A successful save leaves the draft without
destinations or a scheduled time.

An official marketplace submission references this directory in the public
repository at a full commit SHA. Source publication and a marketplace PR are
separate from xAI review, acceptance, and each user's decision to install.

References: [Grok plugin documentation](https://docs.x.ai/build/features/skills-plugins-marketplaces),
[MCP configuration](https://docs.x.ai/build/features/mcp-servers), and
[xAI marketplace contribution guide](https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md).

## License and support

MIT. See [LICENSE](LICENSE). Maintained by Sync Socials / Evolve AI LLC, with source
published by Damiano Tobasco in the [Sync Socials Agent repository](https://github.com/DamianoTobasco/sync-socials-agent).
Product: [Sync Socials](https://sync-socials.com).
Support: [contact@sync-socials.com](mailto:contact@sync-socials.com).
