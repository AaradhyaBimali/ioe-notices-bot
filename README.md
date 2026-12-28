# IOE Notices Bot 🤖

A small GitHub Actions bot that watches Institute of Engineering (IOE), Tribhuvan University notice pages and posts new notices to a Discord channel via a webhook.

## What it does

- Checks these pages every **30 minutes** (at `:00` and `:30` UTC):
  - `https://exam.ioe.tu.edu.np/notices` — results, exam routines, forms
  - `https://ioe.tu.edu.np/notices` — general IOE notices
- Tracks already-seen notice links in [`seen.json`](seen.json), which is committed back to the repo after each run.
- Sends **no message** for notices that were already present on the first run, so the channel isn't flooded.
- **Result notices** (`Result ...` / `नतिजा`) ping `@everyone`; all other notices are posted without a ping.

## Files

| File | Purpose |
|---|---|
| [`notice_bot.py`](notice_bot.py) | Scrapes both notice pages, compares against `seen.json`, and posts new notices to the Discord webhook |
| [`.github/workflows/notices.yml`](.github/workflows/notices.yml) | Scheduled workflow (`17,47 * * * *` UTC) with `workflow_dispatch` for manual runs |
| [`seen.json`](seen.json) | List of notice URLs already recorded |

## Setup

1. Use a **public** repository so GitHub Actions scheduled runs are free.
2. In Discord, go to **Edit Channel → Integrations → Webhooks**, create a webhook in your notices channel, and copy its URL.
3. In GitHub, go to **Settings → Secrets and variables → Actions** and add a secret named `DISCORD_WEBHOOK` with the webhook URL.
4. Run **Actions → Check notices → Run workflow** once. This records the existing notices in `seen.json` without posting to Discord.
5. Scheduled runs then check every 30 minutes and post any new notices automatically.

> Treat `DISCORD_WEBHOOK` as a password — anyone with the URL can post to your channel.
