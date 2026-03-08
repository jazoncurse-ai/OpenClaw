# Telegram multi-account + agent binding schema

Use this pattern when converting from one Telegram bot to two bots.

## Minimal config shape

```json
{
  "agents": {
    "defaults": { "workspace": "${MAIN_WORKSPACE}" },
    "list": [
      { "id": "main", "workspace": "${MAIN_WORKSPACE}", "default": true },
      { "id": "${SECOND_AGENT_ID}", "workspace": "${SECOND_WORKSPACE}" }
    ]
  },
  "bindings": [
    { "agentId": "main", "match": { "channel": "telegram", "accountId": "default" } },
    { "agentId": "${SECOND_AGENT_ID}", "match": { "channel": "telegram", "accountId": "${SECOND_ACCOUNT_ID}" } }
  ],
  "channels": {
    "telegram": {
      "enabled": true,
      "dmPolicy": "pairing",
      "groupPolicy": "allowlist",
      "groupAllowFrom": ["${OWNER_TELEGRAM_ID}"],
      "accounts": {
        "default": {
          "name": "${PRIMARY_BOT_NAME}",
          "botToken": "${PRIMARY_BOT_ENV_REF}"
        },
        "${SECOND_ACCOUNT_ID}": {
          "name": "${SECOND_BOT_NAME}",
          "botToken": "${SECOND_BOT_ENV_REF}",
          "allowFrom": ["${OWNER_TELEGRAM_ID}"]
        }
      }
    }
  }
}
```

## Rules

- `TELEGRAM_BOT_TOKEN` is env fallback only for `default`; named accounts should use explicit env refs in config.
- Put account-specific DM permissions under `channels.telegram.accounts.<id>.allowFrom` when the second bot should immediately answer known operators.
- Use `bindings` to route by `channel=telegram` + `accountId=<id>`.
- Keep base Telegram settings at the channel root unless they truly differ per account.
- If the second bot is admin-only, prefer a separate workspace and separate agent id.
