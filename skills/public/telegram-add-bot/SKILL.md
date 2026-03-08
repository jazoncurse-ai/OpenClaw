---
name: telegram-add-bot
description: Add a second or additional Telegram bot account to OpenClaw, convert single-account Telegram config into multi-account mode, create an optional dedicated admin agent workspace, add agent bindings by Telegram accountId, and package the setup as a reusable template. Use when configuring bot1/bot2 style Telegram architectures, separating a public assistant bot from an admin/debug bot, or turning a one-bot OpenClaw install into a multi-bot routed setup without leaking personal tokens, user IDs, or local paths.
---

# Telegram Add Bot

Create or extend a multi-account Telegram setup for OpenClaw.

## Workflow

1. Read `references/config-schema.md` for the expected config shape.
2. Read `references/safety-and-templating.md` before touching secrets or user-specific values.
3. Copy the template workspace from `assets/templates/workspace-admin/` when creating a dedicated admin agent workspace.
4. Run `scripts/apply_telegram_add_bot.py` to patch `openclaw.json`.
5. Review the generated config diff.
6. Restart the gateway and verify both Telegram accounts start.

## Required inputs

Collect these values before running the script:

- Path to `openclaw.json`
- Existing primary Telegram env var name (default: `TELEGRAM_BOT_TOKEN`)
- New account id (example: `admin`)
- New account display name (example: `Bot 2`)
- New Telegram env var name (example: `TELEGRAM_BOT2_TOKEN`)
- Telegram user ids allowed to DM the new bot (optional but recommended)
- Whether to create a dedicated agent workspace for the new bot
- Agent id to bind the new account to (example: `admin`)
- Workspace path for that new agent

## Constraints

- Never write literal Telegram bot tokens into committed files.
- Replace user ids, usernames, workspace paths, bot names, and account ids with variables in shared artifacts.
- Preserve existing top-level Telegram settings when migrating to `channels.telegram.accounts`.
- Keep `default` bound to the main agent unless the user explicitly asks otherwise.
- If `agents.list` or `bindings` already exist, merge carefully instead of deleting user data.

## Bundled resources

- `scripts/apply_telegram_add_bot.py` — deterministic config patcher
- `references/config-schema.md` — example config patterns
- `references/safety-and-templating.md` — secret-handling rules and publish checklist
- `assets/templates/workspace-admin/` — starter files for an admin/debug agent workspace
