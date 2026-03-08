# telegram-add-bot

Add a second Telegram bot to OpenClaw, migrate Telegram config to multi-account mode, and optionally bind the new bot to a separate admin/debug agent.

## What it does

- Converts `channels.telegram` from single-account to multi-account layout
- Preserves existing Telegram settings
- Adds a second Telegram bot account using an environment variable reference
- Optionally allows specific Telegram user IDs to DM the new bot immediately
- Adds `agents.list` entries and `bindings` so bot1 and bot2 can route to different agents
- Includes a starter admin workspace template

## Included

- `SKILL.md`
- `scripts/apply_telegram_add_bot.py`
- `references/`
- `assets/templates/workspace-admin/`

## Safe publishing notes

This package uses placeholders instead of real:

- Telegram bot tokens
- Telegram user IDs
- Local machine paths
- private security values

## Example

```bash
python3 scripts/apply_telegram_add_bot.py \
  --config ~/.openclaw/openclaw.json \
  --second-env TELEGRAM_BOT2_TOKEN \
  --second-account-id admin \
  --second-bot-name "Bot 2" \
  --owner-id 123456789 \
  --main-workspace ~/.openclaw/workspace \
  --second-workspace ~/.openclaw/workspace-admin \
  --second-agent-id admin \
  --backup
```

---

# telegram-add-bot（中文）

给 OpenClaw 添加第二个 Telegram Bot，把 Telegram 配置迁移到多账号模式，并可选地把新 bot 绑定到独立的 admin/debug agent。

## 功能

- 把 `channels.telegram` 从单账号结构转成多账号结构
- 保留现有 Telegram 配置
- 通过环境变量引用添加第二个 Telegram bot
- 可选：直接放行指定 Telegram 用户私聊新 bot
- 自动补充 `agents.list` 和 `bindings`，实现 bot1 / bot2 分流
- 附带一个 admin workspace 模板

## 包含内容

- `SKILL.md`
- `scripts/apply_telegram_add_bot.py`
- `references/`
- `assets/templates/workspace-admin/`

## 安全说明

这个包里已经把以下内容替换成变量：

- Telegram bot token
- Telegram 用户 ID
- 本机绝对路径
- 私有安全信息

## 示例

```bash
python3 scripts/apply_telegram_add_bot.py \
  --config ~/.openclaw/openclaw.json \
  --second-env TELEGRAM_BOT2_TOKEN \
  --second-account-id admin \
  --second-bot-name "Bot 2" \
  --owner-id 123456789 \
  --main-workspace ~/.openclaw/workspace \
  --second-workspace ~/.openclaw/workspace-admin \
  --second-agent-id admin \
  --backup
```
