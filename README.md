# Sync Socials Agent

Draft, schedule and publish social posts from your AI assistant. Sync Socials
connects to 11 social platforms and provides 18 hosted MCP tools for drafts,
media, template videos, the posting queue and delivery checks.

[Website](https://sync-socials.com) · [Setup guides](https://sync-socials.com/ai-social-media-agent.html) · [Dashboard](https://app.sync-socials.com) · [Partner program](https://sync-socials.com/referral.html)

## Choose your client

| Client | Setup |
|---|---|
| [ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6aa34384b94c8191b55a7ec5877ee11f) | [Sign in as the workspace owner](https://sync-socials.com/chatgpt.html#connection) and try the sample caption. |
| [Claude apps, Cowork and Claude Code](https://claude.ai/customize/plugins/id/f091ce5c-7b5a-4d77-9f15-30495acd504a%40anthropic-plugin-directory) | Check for **Connected** in Claude, then [save a free draft](https://sync-socials.com/claude.html#drafts). [Setup help](https://sync-socials.com/claude.html#connection) includes manual connection steps if needed. |
| [Gemini CLI](https://geminicli.com/extensions/) | [Install the extension](docs/gemini-setup.md) and sign in through your browser. Use `/mcp auth sync-socials` if needed. |
| Cursor CLI | [Install from GitHub](docs/cli-setup.md#cursor-cli), open `/mcp` and sign in through your browser. |
| Grok Build CLI | [Install from GitHub](docs/cli-setup.md#grok-build-cli) and sign in from `/mcps`. |
| Codex, OpenClaw and compatible clients | [Configure remote MCP](https://sync-socials.com/social-media-mcp-server.html#setup) and optionally install the skill below. |

**Save a free first draft** in ChatGPT, Claude, Gemini CLI, Cursor CLI or Grok Build CLI.
Sign in as the Sync Socials workspace owner, approve the connection and
[ask to save a caption](#create-your-first-draft). You can start without a
card, trial, API key or social account. Each client has its own usage limits.

The [Cursor and Grok Bot](plugins/cursor-sync-socials/README.md) and
[Grok Build](plugins/grok-sync-socials/README.md) packages are available from
source. Muse is in review. See [distribution status](docs/distribution.md) for
marketplace availability and [reviewer instructions](docs/muse-review.md)
for the Muse test environment.

## Install the standalone skill

If you installed a plugin above, skip to [your first draft](#create-your-first-draft).
For other clients that support Agent Skills, run this command.

```bash
npx skills add DamianoTobasco/sync-socials-agent --skill sync-socials-agent -g
```

The standalone skill provides instructions. Connect the server separately
to make the tools available.

## Connect the MCP server

**Manual API-key setup** is for clients that use a workspace key. Gemini CLI,
Cursor CLI and Grok Build include the server and use browser sign-in.
[Gemini key setup](docs/gemini-setup.md#optional-workspace-key) is available separately.
Enable only one Sync Socials connection per client to avoid duplicate tools
or a write to a different workspace.

| | |
|---|---|
| **Endpoint** | `https://app.sync-socials.com/api/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | `Authorization: Bearer <SYNC_SOCIALS_API_KEY>` |

Create or use your workspace API key in settings at [app.sync-socials.com](https://app.sync-socials.com).
API keys require an eligible trial or paid plan. Growth supports one active
key and Agency supports three. Replacing or revoking a key affects every
client using it. A key grants workspace read/write access, including
publishing, and has no automatic expiry.

```json
{
  "name": "sync-socials",
  "transport": "streamable-http",
  "url": "https://app.sync-socials.com/api/mcp",
  "headers": {
    "Authorization": "Bearer <SYNC_SOCIALS_API_KEY>"
  }
}
```

For OpenClaw, set `SYNC_SOCIALS_API_KEY` in the client environment through a secret manager. In a POSIX shell, preserve the single quotes so the command stores the variable reference.

```bash
openclaw mcp set sync-socials '{"url":"https://app.sync-socials.com/api/mcp","transport":"streamable-http","headers":{"Authorization":"Bearer ${SYNC_SOCIALS_API_KEY}"}}'
```

## Create your first draft

After connecting, ask the agent which Sync Socials workspace is connected.
Check its name, then try this prompt.

> Save one text draft in Sync Socials titled “Weekend hours” with the caption
> “Our café is open Saturday from 8 to 2.” Leave hashtags, media and social
> accounts empty. Read it back and show the draft link and status.
> Do not schedule or publish.

Open the link or [Drafts](https://app.sync-socials.com/app/drafts) and edit
the caption. Connect a destination when you are ready to schedule or publish.
Those actions require an active trial or paid plan.

## Preview a branded Reel before scheduling it

The Blueprint template turns a short script into a vertical video in your
brand colours without source footage. Rendering and scheduling require a
trial or paid plan. Try this in an agent that exposes both template tools.

> Use the Blueprint template to show how our bakery prepares a weekend bread
> box. We bake two loaves, wrap them and pack them for pickup. Show me the
> script and Instagram caption for approval and wait.

After you approve the script, ask the agent to render the video.

> Render the approved script as a vertical video. Save it with the approved
> caption as a draft and show me the preview. Leave the schedule empty.

Review the finished video and caption. To schedule the Reel, choose a
[professional Instagram account linked to a Facebook Page](https://sync-socials.com/instagram-scheduler.html)
and give the agent the date, time and time zone for that draft.

## API usage

Growth and Agency each include 6,500 counted API requests and 1,500 post changes
per workspace per UTC calendar month. All API keys and connected assistants
share those amounts. Scheduling a post in one call uses one change. Editing
it later uses another. X publishing and video production have separate limits.

For free exploration through a linked assistant, the limits are 5,000 requests
and 750 post changes per month. Scheduling and publishing require a trial or
paid plan. Before a batch, call `syncsocials_get_workspace`. Compare
`usage.requestCount` and `usage.postMutationCount` with the allowances in
`usage.limits`. The counters reset at `usage.resetAt`.

## Tools

The hosted server offers 18 tools. The table also covers one optional
local file import tool for self-hosted servers.

| Tool | What it does |
|---|---|
| `syncsocials_get_workspace` | Read workspace settings, timezone, plan limits, publishing capabilities, and X eligibility/usage |
| `syncsocials_list_connections` | List connected social accounts and their IDs |
| `syncsocials_list_media` | Browse the media library |
| `syncsocials_upload_media_from_url` | Upload media from an HTTPS URL |
| `syncsocials_create_media_upload` | Start an upload of an image or video from the user's computer; returns a one-time HTTPS PUT URL and a ready `curl` command (expires after 30 minutes; images up to 25 MB, videos up to 250 MB) |
| `syncsocials_complete_media_upload` | Finish that upload and return its media asset ID; safe to repeat |
| `syncsocials_upload_media_from_local_file` | Self-hosted setups only: import from allowed folders on the Sync Socials server. Not offered on the hosted endpoint, and cannot read a client device's files |
| `syncsocials_create_content_draft` | Save an untargeted content concept for later |
| `syncsocials_get_brand_profile` | Read saved business profiles |
| `syncsocials_generate_viral_concepts` | Generate content concepts from a brand brief |
| `syncsocials_produce_viral_video` | Assemble a short video from a concept, existing footage, text and music |
| `syncsocials_get_content_templates` | List video templates or read a template's recipe, field limits and sample |
| `syncsocials_render_content_template` | Render an approved script as a branded vertical video and save a draft without source footage |
| `syncsocials_create_post` | Save a targeted draft, publish now, schedule a post or use the next free queue slot |
| `syncsocials_get_post` | Read a single post |
| `syncsocials_list_posts` | List drafts, scheduled and published posts |
| `syncsocials_update_post` | Edit content, targets, timing or media, or add a draft to the posting queue |
| `syncsocials_publish_post` | Publish an existing draft now |
| `syncsocials_delete_post` | Delete a draft or cancel a scheduled post |

## Example prompts

Once connected, talk to your agent normally:

- Post this Reel to TikTok, Instagram, Facebook and YouTube Shorts at 6pm.
- Queue five posts from the drafts folder across this week at 9am.
- Generate a month of content from sync-socials.com and schedule the best twelve.
- What is scheduled for the rest of the week? Move Friday's post to Saturday morning.

## Platforms

| Platform | Support |
|---|---|
| TikTok | Image and video posts; direct post and scheduling with the creator's privacy level and posting consent |
| Instagram | Image and video posts to a business or creator account linked to a Facebook Page |
| Facebook | Text, image and video posts to Pages; personal profiles are unsupported |
| YouTube | Video only, exactly one video asset per post, privacy control |
| LinkedIn | Text and image posts to personal profiles |
| Threads | Text, image and video posts |
| Bluesky | Text and image posts |
| Telegram, Discord, Slack | Posts to connected chat destinations, within their media limits |
| X / Twitter | Text, up to four photos, or one video; active paid Growth only, with separate attempt and usage limits |

X is available through the same MCP endpoint and post tools. Read `xUsage` and
`postingCapabilities` from `syncsocials_get_workspace`, then the selected
account's capabilities from `syncsocials_list_connections`. Trials and unpaid
review access exclude X. The default workspace allowance is 50 X attempts per
month, 10 per day, including 3 link-post attempts per month; each stable X account
also has 30 monthly and 3 daily attempts shared across workspaces. Reserved
failures count, and media can exhaust the included usage budget sooner. Check
the returned usage and UTC reset times before planning a batch.

X captions allow 280 weighted characters including overrides and hashtags.
Posts support up to four photos or one MP4 video up to 140 seconds and 50 MiB
after processing. GIFs, multi-post threads, and DMs are unsupported. Never automatically
retry an ambiguous publish result; inspect the saved post and actual destination
first. See the [agent workflow](skills/sync-socials-agent/SKILL.md#x-publishing).

For Facebook Pages and linked Instagram professional accounts, open
[Connections](https://app.sync-socials.com/app/connections), grant publishing
access and select the accounts you want to use.

## Safety

- The skill defaults to creating **drafts**. It only schedules or publishes when you clearly ask.
- Check the workspace before approving access. Revoke browser connections under [Settings → Connected agents](https://app.sync-socials.com/app/settings#agents).
- Social accounts connect through each platform's official OAuth login. Sync Socials never sees your passwords.
- Keep credentials out of chats and repositories. Store manual keys in your client's secret storage and revoke them under [Settings → API](https://app.sync-socials.com/app/settings#api).

Content generation also depends on available tools and providers. Generation
performed by your agent uses that runtime's capabilities; hosted Sync Socials
concept generation needs a configured workspace AI provider and uses its
allowance. Video assembly combines existing footage, text and music. Do not
assume an agent subscription includes every hosted generation feature.

## Partners

If you make tutorials or help clients connect their agents, the
[Sync Socials partner program](https://sync-socials.com/referral.html) offers
30% recurring commission on eligible subscription revenue, subject to its terms.
Use an issued partner link and disclose the commercial relationship. A listing,
installation or ordinary campaign URL does not automatically earn commission.

## REST fallback

For manual integrations, use a workspace API key with `https://app.sync-socials.com/api/v1`. Assistant sign-in tokens are limited to MCP.

```text
POST   /media/uploads
GET    /posts
POST   /posts
GET    /posts/:id
PATCH  /posts/:id
DELETE /posts/:id
POST   /posts/:id/publish
```

The same plan access, rate limits and usage limits apply to both MCP and REST.

## License

MIT. See [LICENSE](LICENSE).
