#!/usr/bin/env python3
import argparse
import json
import shutil
from pathlib import Path


def load_json(path: Path):
    return json.loads(path.read_text())


def save_json(path: Path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def ensure_agent(agents_list, agent_id, workspace, default=False):
    for item in agents_list:
        if item.get('id') == agent_id:
            item['workspace'] = workspace
            if default:
                item['default'] = True
            return
    entry = {'id': agent_id, 'workspace': workspace}
    if default:
        entry['default'] = True
    agents_list.append(entry)


def upsert_binding(bindings, agent_id, channel, account_id):
    wanted = {'agentId': agent_id, 'match': {'channel': channel, 'accountId': account_id}}
    for i, item in enumerate(bindings):
        m = item.get('match', {})
        if m.get('channel') == channel and m.get('accountId') == account_id:
            bindings[i] = wanted
            return
    bindings.append(wanted)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--primary-env', default='TELEGRAM_BOT_TOKEN')
    ap.add_argument('--second-env', required=True)
    ap.add_argument('--second-account-id', required=True)
    ap.add_argument('--second-bot-name', required=True)
    ap.add_argument('--owner-id', action='append', default=[])
    ap.add_argument('--main-workspace', default='${MAIN_WORKSPACE}')
    ap.add_argument('--second-workspace', default='${SECOND_WORKSPACE}')
    ap.add_argument('--second-agent-id', default='admin')
    ap.add_argument('--backup', action='store_true')
    args = ap.parse_args()

    path = Path(args.config).expanduser()
    data = load_json(path)
    if args.backup:
        shutil.copy2(path, path.with_suffix(path.suffix + '.bak'))

    channels = data.setdefault('channels', {})
    tg = channels.setdefault('telegram', {})

    base = dict(tg)
    accounts = dict(base.pop('accounts', {}))
    root_bot = base.pop('botToken', None)

    default_account = accounts.get('default', {})
    if root_bot and 'botToken' not in default_account:
        default_account['botToken'] = root_bot
    if 'botToken' not in default_account:
        default_account['botToken'] = '${' + args.primary_env + '}'
    if 'name' not in default_account:
        default_account['name'] = 'Bot 1'
    accounts['default'] = default_account

    second = accounts.get(args.second_account_id, {})
    second['name'] = args.second_bot_name
    second['botToken'] = '${' + args.second_env + '}'
    if args.owner_id:
        second['allowFrom'] = [str(x) for x in args.owner_id]
    accounts[args.second_account_id] = second

    tg.clear()
    tg.update(base)
    tg['accounts'] = accounts

    agents = data.setdefault('agents', {})
    agents_list = agents.setdefault('list', [])
    ensure_agent(agents_list, 'main', args.main_workspace, default=True)
    ensure_agent(agents_list, args.second_agent_id, args.second_workspace)

    bindings = data.setdefault('bindings', [])
    upsert_binding(bindings, 'main', 'telegram', 'default')
    upsert_binding(bindings, args.second_agent_id, 'telegram', args.second_account_id)

    save_json(path, data)
    print(f'Updated {path}')


if __name__ == '__main__':
    main()
