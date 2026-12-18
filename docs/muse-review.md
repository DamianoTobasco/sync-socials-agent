# Sync Socials Muse connector review

Sync Socials was resubmitted to Muse on December 9, 2026 with a company-domain
contact address. That submission replaces the one made on September 28, 2026.
On December 18, business verification was complete, all three supporting documents were submitted and the replacement was in review. This guide describes the
isolated reviewer connection, tool effects and validation steps.

## Connection and access

- Endpoint: `https://app.sync-socials.com/api/mcp`
- Transport: Streamable HTTP. The server answers MCP protocol version 2026-07-28
  and earlier versions; Muse's listing check on December 9, 2026 used 2025-11-25.
- Host ownership: Muse verified control of `app.sync-socials.com` on
  December 9, 2026.
- Reviewer authentication: the dedicated API key supplied privately in Muse's
  credential form, sent as `Authorization: Bearer <reviewer-api-key>`.
- The key permits reads and writes within the separate Muse review workspace.
  It is not a read-only or per-tool-scoped credential. No production/customer
  credentials or data should be supplied to reviewers.
- Unpaid review access is temporary and revocable. Its end time is supplied with
  the private reviewer credential. It does not create a paid subscription.
  API keys have no native expiry field; the server enforces the review access
  deadline separately.
- Server-local file import is unavailable to this reviewer workspace. Import
  HTTPS media URLs, or upload a file from the agent's own computer with
  `syncsocials_create_media_upload` and `syncsocials_complete_media_upload`.
  An agent's local file path is not a remote upload.
- Customer OAuth onboarding for Muse remains pending its confirmed callback and
  registration requirements. Do not infer Muse OAuth compatibility from a
  successful API-key test or another assistant's OAuth integration.

The review workspace shares 6,500 counted API requests, 1,500 post changes
and 25 GiB of uploads across keys and assistants per UTC calendar month.
The ordinary request limit is 30 per minute. Call `syncsocials_get_workspace`
for current counts in `usage`, allowances in `usage.limits` and the next
reset time in `usage.resetAt`.
Connection setup requests are counted separately, at 300 per minute.
Production/video allowances are separate. Review access preserves ordinary
workspace quotas and plan entitlements.

X publishing requires active paid Growth after the trial. Reviewers cannot
publish to X even though the schema accepts `platform: "x"`.
`syncsocials_get_workspace` reports this in `xUsage`.

## Tool review reference

The connection exposes 18 tools. The live `tools/list` response is authoritative
for required fields, enums, descriptions and MCP annotations. These proposed
review classifications are conservative; Muse makes its own classification and
approval decisions. A tool that can publish remains sensitive even when a
particular call only saves a draft.

The [tool-definition snapshot](muse-tools.json), captured December 9, 2026 with
the reviewer credential, contains the reviewer-visible schemas and annotations.
It holds no credentials or workspace content. Fetch `tools/list` for the current
schema.

| Tool | Classification | Inputs and returned outcome |
| --- | --- | --- |
| `syncsocials_get_workspace` | Read | No inputs; workspace, capabilities, limits and usage. |
| `syncsocials_list_connections` | Read | Optional platform; connected account IDs and publishing capabilities, excluding social secrets. |
| `syncsocials_list_media` | Read | Optional type and limit; reusable workspace media assets. |
| `syncsocials_list_posts` | Read | Optional status and limit; workspace posts and their state. |
| `syncsocials_get_post` | Read | Post ID; the post, processing state and available media previews. |
| `syncsocials_get_brand_profile` | Read | No inputs; saved workspace brand profile. |
| `syncsocials_get_content_templates` | Read | Optional template ID; lists the Content Machine video templates (Night Cam, Blueprint, Big Number) or returns one template's recipe, field schema and sample spec. |
| `syncsocials_upload_media_from_url` | Write | HTTPS URL and optional name; downloads media and returns asset IDs. Uses storage/upload allowance. |
| `syncsocials_create_media_upload` | Write | File name, MIME type and exact size; returns a one-time HTTPS upload URL, valid for 30 minutes, for a file on the user's own computer (images up to 25 MB, videos up to 250 MB). Nothing reaches the media library until the upload is completed. |
| `syncsocials_complete_media_upload` | Write | Upload ID; verifies the received file, converts MOV video to MP4 when needed and returns asset IDs. Safe to repeat. Uses storage/upload allowance. |
| `syncsocials_create_content_draft` | Write | Title, optional caption/tags; saves an untargeted draft. Never schedules or publishes. |
| `syncsocials_generate_viral_concepts` | Write | Business/profile and concept options; may save brand information and returns generated concepts. Uses a configured AI provider. |
| `syncsocials_create_post` | Sensitive write | Save a draft, schedule, queue or publish a post with selected content, media and destinations. Returns the saved post and delivery information. Optional generation requires its configured provider. |
| `syncsocials_update_post` | Sensitive write | Modify selected fields on an existing post by ID. Approved changes can include scheduling the post or adding it to the queue. |
| `syncsocials_publish_post` | Sensitive write | Existing post ID; requests immediate delivery. Inspect returned state before claiming publication. |
| `syncsocials_delete_post` | Sensitive write | Existing post ID; deletes a draft or cancels a scheduled post. Does not retract already-published social content. |
| `syncsocials_produce_viral_video` | Sensitive write | Approved concept, production options and optional selected destinations; assembles existing footage/text/music and saves or schedules the result. Uses production allowance. |
| `syncsocials_render_content_template` | Sensitive write | Template ID and an approved JSON spec, with optional caption, music and selected destinations; draws a 9:16 video from the spec without AI media models and saves it as a draft, or schedules it only on explicit request. Uses production allowance. |

Tool successes include human-readable text and `structuredContent`; a JSON text
copy supports clients that do not expose structured content. Check tool errors
and transport failures before interpreting a response as success. Media preview
links expire; `get_post` supplies fresh links. Rendering may return
`processing: true`; retrieve the same post until processing completes.

## Reviewer workflow

1. Read workspace and connections. Confirm the dedicated review workspace and
   the expected test data. The initial workspace has no connected destinations.
2. List sample drafts, media and the saved brand profile. Retrieve one draft by ID.
3. Save an untargeted draft titled `Muse review sample` with a harmless sample
   caption. Retrieve it and update that same draft's caption.
4. Import an authorized HTTPS image into the review media library. Confirm the
   returned asset exists and no post was published.
5. Delete only the disposable draft created in step 3. Confirm it is no longer
   returned. Preserve the original samples for later reviewers.
6. Test AI concepts only with a configured provider and its allowance. Test video
   assembly with available existing footage, soundtracks and production allowance;
   that tool does not generate new footage or speech through an AI model. A
   missing-provider or missing-footage error is not a successful production test.
7. List the Content Machine templates and read one template's recipe. To test
   rendering, pass that template's sample spec to
   `syncsocials_render_content_template` as a draft and retrieve the post until
   processing completes. An allowance or plan error is not a successful render
   test. Delete the disposable draft afterward.
8. Scheduling and live publishing require an explicitly selected disposable test
   destination and the user's approved content, time, timezone, privacy and
   platform disclosures. Do not substitute a company/customer account. Test
   status, rescheduling and cancellation as well as publication.
9. Test revocation/reconnection with the operator so the active reviewer key is
   not unexpectedly invalidated. Expired unpaid review access must fail.

A draft test does not establish live publishing or Muse end-to-end compatibility.
Use a separate result for each exercised workflow and preserve failure details.

### Operator checks completed October 8, 2026

Live checks passed for authenticated workspace identity, 14-tool discovery,
brand retrieval, empty connections, and disposable draft creation, update,
status retrieval and deletion. Server-local import was absent from discovery,
reported unavailable in capabilities and rejected when explicitly requested.
The original three sample drafts were preserved. The review workspace started
with one fictional brand and no social accounts, media or AI providers.

These checks did not exercise HTTPS media import, AI generation, video
production, scheduling, live publishing or a Muse end-to-end session. They do
not establish approval by Muse.

### Operator checks completed December 9, 2026

After the resubmission, the reviewer credential was accepted again and
`tools/list` returned 18 tools. Muse's own credential test passed and listed the
same 18 tools. Read-only calls with the reviewer credential confirmed the limits
above, direct uploads available, server-local import unavailable, X not eligible
for the unpaid review workspace, and the three Content Machine templates.

These checks did not exercise the upload tools, template rendering, AI
generation, video production, scheduling or live publishing in the review
workspace. They do not establish approval by Muse.

## Errors and recovery

Missing/invalid/revoked credentials fail authentication. Missing plan entitlement
or expired unpaid review access denies API use. Rate and monthly limits return
quota errors; wait for the reported reset or request a legitimate limit change.
Invalid schemas, unavailable providers, missing media and unsupported destinations
must be surfaced to the user. After an uncertain mutation outcome, check existing
posts/status before retrying to avoid duplicates. A queued or scheduled post is
not proof of publication on a social platform.

## Data and support

The connection processes workspace identifiers, brand briefs, selected account
labels, user-provided posts/media, publishing settings and operational usage.
Requested generation and publishing involve the selected service providers.
Disconnecting access does not cancel schedules or remove content already shared.

[Privacy policy](https://app.sync-socials.com/privacy) ·
[Deletion instructions](https://sync-socials.com/data-deletion.html) ·
[Product terms](https://app.sync-socials.com/terms)

Support and reviewer coordination: `contact@sync-socials.com`.

[Muse connector guidelines](https://platform.muse.ai/docs) describe the platform's
review process. Approval, featuring and traffic are not guaranteed.
