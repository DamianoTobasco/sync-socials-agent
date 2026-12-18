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
| [Gemini CLI](https://geminicli.com/extensions/) | [Install the extension](docs/gemini-setup.md). Use a workspace API key in the secure setting. |
| Cursor CLI | [Add the Sync Socials marketplace](docs/cli-setup.md#cursor-cli), install in your project and check `/mcp`. |
| Grok Build CLI | [Install from GitHub](docs/cli-setup.md#grok-build-cli) and check the connection with `grok mcp doctor sync-socials`. |
| Codex, OpenClaw and compatible clients | [Configure remote MCP](https://sync-socials.com/social-media-mcp-server.html#setup) and optionally install the skill below. |

**For a free first draft**, link ChatGPT or Claude and [ask to save a caption](#create-your-first-draft).
No card, social destination or AI provider key is needed for that action.
API-key connections require an eligible trial or paid plan. Client subscriptions
are separate.

The [Cursor and Grok Bot](plugins/cursor-sync-socials/README.md) and
[Grok Build](plugins/grok-sync-socials/README.md) packages are available from
source. Muse is in review. See [distribution status](docs/distribution.md) for
marketplace availability and [reviewer instructions](docs/muse-review.md)
for the Muse test environment.

## Install

```bash
npx skills add DamianoTobasco/sync-socials-agent --skill sync-socials-agent -g
```

The skill uses the open Agent Skills format. Your client must also support the
remote MCP connection below to call Sync Socials tools.

## Connect the MCP server

The server is remote, so there is nothing to run locally.

Your client needs remote Streamable HTTP and the authentication method below.
Directory availability and successful sign-in are separate from protocol support;
not every agent or client version has been tested. Installing the skill does not
connect a Sync Socials workspace or social account automatically.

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

After connecting, ask your agent:

> Read my Sync Socials workspace, then create an untargeted draft titled
> "Getting started" with the caption "Our first post is coming soon."
> Show the saved caption and status. Do not schedule or publish.

This uses `syncsocials_get_workspace` and `syncsocials_create_content_draft`.
It needs no social account or AI-generation provider. Open the saved draft,
edit it for your business, then connect a destination in the app when you are
ready to schedule or publish.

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

New and existing customers can connect Facebook Pages and linked Instagram
professional accounts after Meta approval. Each customer must grant publishing
access and select the intended accounts in Sync Socials Connections.

## Safety

- The skill defaults to creating **drafts**. It only schedules or publishes when you clearly ask.
- Access is scoped to an API key you generate and can revoke at any time.
- Social accounts connect through each platform's official OAuth login. Sync Socials never sees your passwords.
- Never commit your API key. Store it in your agent's MCP config or secret storage.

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

If MCP is unavailable, the same operations are available over REST at `https://app.sync-socials.com/api/v1` using the same bearer token:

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
