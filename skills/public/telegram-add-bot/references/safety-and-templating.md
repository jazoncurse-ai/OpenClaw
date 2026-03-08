# Safety and templating

## Never publish

- Real Telegram bot tokens
- Real gateway tokens
- Real API keys
- Real personal Telegram numeric user IDs unless the owner explicitly wants them public
- Real local absolute paths tied to one machine, unless clearly documented as examples only

## Replace with variables

Use placeholders like:

- `${PRIMARY_BOT_ENV_REF}`
- `${SECOND_BOT_ENV_REF}`
- `${OWNER_TELEGRAM_ID}`
- `${MAIN_WORKSPACE}`
- `${SECOND_WORKSPACE}`
- `${SECOND_AGENT_ID}`
- `${SECOND_ACCOUNT_ID}`

## Publish checklist

1. Confirm no secrets exist in `SKILL.md`, `references/`, `assets/`, or scripts.
2. Confirm no personal IDs are hardcoded.
3. Confirm no host-specific paths remain outside clearly labeled examples.
4. Confirm the script accepts parameters instead of assuming one environment.
5. Confirm the skill can be understood without local chat history.
