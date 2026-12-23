# ansible-observability

Deploys the monitoring and logging services. This repository holds the playbooks, a thin inventory and our values. The roles come from collections.

## What it deploys

| App | Role | Tag |
| --- | --- | --- |
| UniFi metrics collector | `jacobpevans.observability.unifi_metrics` | `unifi_metrics` |
| Grafana and VictoriaMetrics | `jacobpevans.observability.grafana_stack` | `grafana` |

Two tags act only when a run names them: `grafana_stack_restart` recreates Grafana's containers, `grafana_alert_status` reports its alerts.

## Layout

- `playbooks/site.yml`: every play of the group. One app: `--tags <tag>`.
- `playbooks/tasks/`: reads the secrets that an app needs, and no others.
- `inventory/`: which groups of guests belong here, and our values in `group_vars/`. The loader comes from `homelab-contracts`.
- `requirements.yml`: the collections and their versions.

## Installation

Install the pinned collections in the Nix development shell:

```sh
nix develop --command ansible-galaxy collection install -r requirements.yml -p .ansible/collections
```

## Usage

Semaphore runs this repository with one template per app, for example `observability-unifi-metrics`. For a dry run, start the template with `--check --diff`.

A run reads these environment variables:

- `BAO_ADDR`, `BAO_CACERT`, `BAO_TOKEN`
- `OPENBAO_APPROLE_APPS_ROLE_ID` and `_SECRET_ID`
- `NETMON_HEC_TOKEN`, only if the event input asks for a token
- `PROXMOX_SUBDOMAIN`, `SPLUNK_HEC_TOKEN`, `GRAFANA_ALERT_SLACK_BOT_TOKEN`, `GRAFANA_ALERT_SLACK_CRITICAL_CHANNEL_ID` for Grafana
- `PROXMOX_SSH_KEY_PATH`, `TOFU_INVENTORY_PATH`, `TOFU_INVENTORY_S3_URI`

## Change it

Open a pull request against `main`. A change to a role belongs in its collection, a change to a value belongs here.

## Validate

```sh
nix develop --command env TOFU_INVENTORY_PATH="$PWD/tests/fixtures/inventory.json" PROXMOX_SUBDOMAIN=apps.example.test \
  ansible-playbook tests/verify_inventory.yml
nix develop --command ansible-playbook tests/template_render/verify/unifi_metrics.yml -e render_tmp=/tmp
nix develop --command pre-commit run --all-files
```
