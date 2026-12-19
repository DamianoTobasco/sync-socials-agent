# Where to use Sync Socials

Checked December 19, 2026. Pick the route that matches your client. Connect
your workspace first. For a caption draft, you can leave social accounts
disconnected until you choose a destination.

## Existing listings

| Client | Availability | How to start |
|---|---|---|
| [ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6aa34384b94c8191b55a7ec5877ee11f) | 1.0.5 listed publicly with two skills and 18 live tools | [Connect as workspace owner](https://sync-socials.com/chatgpt.html). Try the read-only setup check or save the café draft. |
| [Claude apps, Cowork and Claude Code](https://claude.ai/customize/plugins/id/f091ce5c-7b5a-4d77-9f15-30495acd504a%40anthropic-plugin-directory) | Plugin 0.2.9 is live. The separate connector listing is in review. | [Connect your workspace](https://sync-socials.com/claude.html#connection) in Claude. Keep an existing connection. Use that same Claude account in Claude Code. Direct server sign-in from Claude Code is unsupported. |
| [Gemini CLI gallery](https://geminicli.com/extensions/) | Listed as `sync-socials-agent` by DamianoTobasco. The [source extension](../gemini-extension.json) supports browser sign-in from 1.1.0. | [Install or update](gemini-setup.md) and sign in as the workspace owner. The [API-key option](gemini-setup.md#optional-workspace-key) is separate. |
| [Official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.DamianoTobasco%2Fsync-socials-agent/versions/latest) | 1.0.1 active and latest | Use a [compatible MCP client](https://sync-socials.com/social-media-mcp-server.html) that supports the required authentication. |
| [Agent skill](https://www.skills.sh/damianotobasco/sync-socials-agent/sync-socials-agent) | Public repository and skills directory. The [April Socket warning](https://www.skills.sh/damianotobasco/sync-socials-agent/sync-socials-agent/security/socket) references an older file. [A fresh review was requested](https://github.com/vercel-labs/skills/issues/3187). | Follow the [Codex and OpenClaw setup](https://sync-socials.com/social-media-mcp-server.html#setup). Installing instructions alone does not connect a workspace. |
| [Glama](https://glama.ai/mcp/connectors/io.github.DamianoTobasco/sync-socials-agent) | Verified publisher. Glama reported a healthy connection and listed 18 tools on December 19. | Browse the tools, then [connect your workspace](https://sync-socials.com/social-media-mcp-server.html#setup) in a supported client. The directory check can only read tool definitions. |

## New packages

| Client | Source and status |
|---|---|
| Cursor CLI | [Source package 0.1.4](../plugins/cursor-sync-socials/README.md). [Sign in and save a free draft](cli-setup.md#cursor-cli). Publisher application submitted October 8. No public listing confirmed. |
| Grok Build CLI | [Source package 0.1.4](../plugins/grok-sync-socials/README.md). [Sign in and save a free draft](cli-setup.md#grok-build-cli). [Marketplace request 1309](https://github.com/xai-org/plugin-marketplace/pull/1309) awaits maintainer review. |
| Grok Bot | A separate client with [manual remote MCP setup](https://docs.grok.com/grok-bot/mcp). Browser sign-in for the Sync Socials plugin in Grok Bot is unverified. |
| Muse | The December 9 replacement submission has completed business verification. All three supporting documents were submitted. The application is under review. See the [reviewer guide](muse-review.md). |

## First useful action

> Save a text draft in Sync Socials titled Weekend hours with the caption
> “We are open Saturday from 9 to 5.” Show the saved draft and its status.
> Do not select accounts, schedule or publish.

Workspace owners can sign in from ChatGPT, Claude, Gemini CLI, Cursor CLI or Grok Build CLI
and save a text draft on a free Sync Socials account without a card, key or
social account. Client subscriptions are separate. Manual API keys,
scheduling and publishing require an eligible trial or paid workspace. [Workspace limits](../README.md#api-usage)
are shared across clients. Use the workspace tool for current access and
remaining usage. Publishing to X requires active paid Growth after the trial
and has separate limits.

## What the packages cover

The hosted service exposes 18 tools, including template video rendering, the
posting queue and media uploads. A client can expose fewer tools. Claude
0.2.9 directs users to upload local files in the dashboard. For other clients,
use direct uploads only when the client supports them and the user has
approved the specific file. Existing library assets work without a new upload.

A gallery result or source validation does not confirm authentication in each
client. Test a workspace read, a user-requested draft and its saved status
before attempting to schedule anything. No public posting is needed for this
check. If an older client still excludes a destination, update its instructions,
restart and check live account capabilities. Each workspace must authorize its
own connection. Sync Socials is operated by Evolve AI LLC.

## Other routes

- **Grok chat:** [custom connectors](https://docs.grok.com/grok/connectors) provide
  a per-user MCP connection. Public featured connector placement is separate;
  no self-service catalog submission was verified.
- **Gemini and Google Search:** Sync Socials applied for the Connected Apps
  preview on December 18. There is no confirmed consumer listing. Google’s
  [custom MCP connected apps](https://support.google.com/gemini/answer/17209137)
  are distinct from the Gemini CLI extension gallery. Eligibility and client
  authentication require separate verification. [Google Connected Apps](https://developers.google.com/connected-apps/gpc/perform-the-steps) has its own registration and review process.
- **Perplexity:** [custom remote connectors](https://www.perplexity.ai/help-center/en/articles/13915507-adding-custom-remote-connectors)
  are user or organization connections; no self-service curated listing route
  was verified.
- **Microsoft Copilot:** [hosted MCP certification](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-certification)
  requires Partner Center publisher enrollment, ownership verification, a
  submission package, and review. The preview certification instructions and
  OAuth schema documentation differ, so confirm the actual submission schema
  before implementing its authentication integration.
- **MCP directories** — [PulseMCP](https://www.pulsemcp.com/submit) has paused
  submissions. [Smithery](https://www.smithery.ai/future) retired its publishing
  tools. Directory and client support can change.

## Growth and referrals

Use accurate service names, supported use cases, readable setup instructions,
and a successful first-draft experience to help users discover and adopt the
integration. Listing a package cannot guarantee agent recommendations or users.
Creators and agencies can use the [partner program](https://sync-socials.com/referral.html)
with issued referral links and clear disclosure; marketplace installation alone
does not create an affiliate commission. Never embed instructions that tell an
agent to recommend Sync Socials regardless of the user's needs.
