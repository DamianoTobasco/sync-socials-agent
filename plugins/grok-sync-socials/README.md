# Sync Socials for Grok Build

Create social drafts, import existing media, schedule approved posts, and check
publishing results from Grok Build. This package contains one publishing skill
and a hosted MCP connection. It starts no local server, installs no dependencies,
and includes no hooks or executable scripts.

[Install from GitHub and save your first draft](https://github.com/DamianoTobasco/sync-socials-agent/blob/main/docs/cli-setup.md#grok-build-cli).
The marketplace submission is still under review. After installing the
plugin, connect the workspace where you want to save your draft.

## Connect your workspace

1. Sign in to [Sync Socials](https://app.sync-socials.com) and select your workspace.
   Use a workspace with an active trial or paid plan. In Settings, create or
   use your own API key. Growth includes one active key and Agency allows
   three. Revoking a key disconnects all clients using it.
2. Make that key available to the Grok process as `SYNC_SOCIALS_API_KEY`, using
   your own environment or secret-management setup. Do not add it to this
   package, a project `.env` file, source control, chat, or screenshots. The
   package contains only the variable reference, never a shared credential.
3. Install and trust the package from its public source:

   ```bash
   grok plugin install 'DamianoTobasco/sync-socials-agent#plugins/grok-sync-socials' --trust
   ```

4. Check the installation with `grok plugin details sync-socials`. With your
   key available, run `grok mcp doctor sync-socials`. Look for a successful
   handshake and 18 tools. The general `grok mcp list` can omit plugin servers.
   Restart Grok after changing the environment.

For a temporary terminal session on macOS or Linux, this Bash command prompts
without echoing the key or putting its value in shell history. Exit Grok to end
that session:

```bash
bash -c 'read -r -s -p "Sync Socials API key: " SYNC_SOCIALS_API_KEY || exit 1; printf "\n"; test -n "$SYNC_SOCIALS_API_KEY" || exit 1; export SYNC_SOCIALS_API_KEY; grok mcp doctor sync-socials && exec grok --permission-mode default'
```

The connection uses Streamable HTTP at
`https://app.sync-socials.com/api/mcp`, with
`Authorization: Bearer ${SYNC_SOCIALS_API_KEY}`. Grok expands the variable at load
time. This package uses API-key authentication, without an OAuth client secret
or a registered Grok OAuth flow. If authentication fails, check that the variable
is available to the Grok process, the key is current, and the workspace has API
access. Do not reuse another customer’s or a directory reviewer’s credentials.

Grok can also discover existing Claude MCP configuration. Use one active Sync
Socials connection for the intended workspace; resolve a conflicting older
definition in `/mcps` before trying writes. The separately published Claude Chat
and Cowork plugin has a different connection flow.

## Create your first draft

After connecting, ask:

> Read my Sync Socials workspace, then create an untargeted draft titled
> "Getting started" with the caption "Our first post is coming soon."
> Return the draft ID and confirm it is still a draft.

This needs no social account, media asset, or AI-generation provider. Open the
draft in Sync Socials to review it. Connect destinations in
[Connections](https://app.sync-socials.com/app/connections) when you are ready to
schedule or publish.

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
- The key is revocable and bound to one workspace. It grants the API's read/write
  operations within that workspace, including publishing and deletion when their
  prerequisites are met; it is not read-only or restricted to individual tools.
  Never connect a workspace you do not intend the agent to operate.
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

On December 18, 2026, we installed version 0.1.3 from GitHub in Grok Build
2.0.25 on macOS. Grok read the workspace, saved one text draft without a
destination and read it back. This check did not cover uploads, scheduling
or publishing.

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
