# Sync Socials for Cursor and Grok Bot

Save a free text draft in Cursor CLI. A new Sync Socials workspace needs
no API key, card, trial or social account for this. The plugin also supports
media, post edits, scheduling and publishing to connected destinations.

## Connect Cursor CLI

1. [Install Sync Socials 0.1.4 from GitHub](https://github.com/DamianoTobasco/sync-socials-agent/blob/main/docs/cli-setup.md#cursor-cli).
2. In `/mcp`, open **Sync-socials (plugin)** and choose **Login**. Keep the
   terminal open. Sign in through your browser as the Sync Socials workspace
   owner or create an account with Google or email.
3. Check the account, workspace and permissions. **Local assistant** means
   the app's identity is unverified. Choose **Allow access** only for a
   request you just started on this computer in a client you trust.
4. Return to Cursor and ask which Sync Socials workspace is connected.
   Check the name before saving anything.

If you upgraded from 0.1.3 and see a 401 after signing in,
[refresh the saved marketplace source](https://github.com/DamianoTobasco/sync-socials-agent/blob/main/docs/cli-setup.md#upgrading-cursor-from-013).
The account may still point to the old version even after reinstalling.

The connection permits reads and writes, including publishing and deletion
when eligible. Disconnect in [Settings → Connected agents](https://app.sync-socials.com/app/settings#agents).
If upgrading from an API-key connection, use only one Sync Socials server.
The plugin uses browser sign-in. Existing manual integrations can keep their
own keys and may stop working if you revoke one.

## Try your first draft

> Save one text draft in Sync Socials titled “Weekend hours” with the caption
> “Our café is open Saturday from 8 to 2.” Leave hashtags, media and social
> accounts empty. Read it back and show the draft link and status.
> Do not schedule or publish.

Open the saved link or [Drafts](https://app.sync-socials.com/app/drafts)
to review it. Scheduling and publishing require an active trial or paid plan.
Connect social accounts inside Sync Socials when you are ready. Supported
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

Campaign concepts require a trial or paid plan. When requested, Sync Socials
sends your brief and brand context to OpenAI or Anthropic, depending on your
workspace configuration. The provider writes the concepts and uses the
workspace’s AI allowance.
Video assembly uses existing footage, text and music.

For a local upload you request, the agent sends the file name, type and size,
then uploads the selected file to Sync Socials over HTTPS using a single-use
token. If your client cannot keep the token private, use the media library or
provide a usable HTTPS media URL.

## Grok Bot custom connection

Grok Bot is separate from Grok Build CLI. Browser sign-in in Grok Bot is
unverified. If you use [custom connectors](https://docs.grok.com/grok-bot/mcp)
with a trial or paid workspace, add a Remote HTTPS connector for
`https://app.sync-socials.com/api/mcp`. In private connection settings set
the Authorization header to Bearer, a space and your own workspace key.
Keep the key out of chat, screenshots and source control. Check the workspace
name before saving content.

## Development and review

The repository's `.cursor-plugin/marketplace.json` points to this package.
Its `mcp.json` contains only the hosted endpoint. There are no install
scripts, hooks, background routines or bundled executables. Follow the
[Cursor local plugin instructions](https://cursor.com/docs/plugins) to test a
copy before marketplace installation. A Cursor CLI test does not confirm
installation in the desktop editor or Grok Bot.

## Support and policies

- [Setup and service information](https://sync-socials.com/ai-social-media-agent.html)
- [Privacy](https://app.sync-socials.com/privacy) · [Terms](https://app.sync-socials.com/terms)
- Support: contact@sync-socials.com
- Maintained by Evolve AI LLC. Plugin source: MIT; hosted service access has its
  own plan and usage terms.
