# ansible-observability

Deploys the monitoring and logging services. This repository holds the playbooks, a thin inventory and our values. The roles come from collections.

## What it deploys

| App | Role | Tag |
| --- | --- | --- |
| UniFi metrics collector | `jacobpevans.observability.unifi_metrics` | `unifi_metrics` |
| Grafana and VictoriaMetrics | `jacobpevans.observability.grafana_stack` | `grafana` |
| Cribl Edge | `dryvist.homelab.cribl_edge` | `cribl_edge` |
| Phoenix | `jacobpevans.observability.phoenix_docker` | `phoenix_docker` |
| Cribl Stream | `jacobpevans.observability.cribl_stream` | `cribl_stream` |
| UniFi poller on the Cribl Stream hosts | `jacobpevans.observability.unpoller` | `unpoller` |
| Cribl packs | `dryvist.homelab.cribl_packs` | `cribl_packs` |
| Prometheus | `jacobpevans.observability.prometheus_stack` | `prometheus` |
| Latency probes | `jacobpevans.observability.network_quality` | `smokeping` |
| Proxmox exporter | `jacobpevans.observability.prometheus_pve_exporter` | `prometheus_pve_exporter` |
| Backup server exporter | `jacobpevans.observability.pbs_exporter` | `pbs_exporter` |
| ntfy push server | `jacobpevans.observability.ntfy_docker` | `ntfy` |
| Status page and uptime monitors | `jacobpevans.observability.status_stack` | `status` |
| Homepage | `jacobpevans.apps.homepage` | `homepage` |
| Glance | `jacobpevans.apps.glance` | `glance` |
| Server-room wall with the repository graph | `jacobpevans.apps.wall` | `wall` |
| ClickHouse with the trace collector | `jacobpevans.observability.clickhouse_docker` | `clickhouse` |
| Langfuse | `jacobpevans.observability.langfuse_docker` | `langfuse` |
| Service watchdog | `jacobpevans.observability.service_deadman` | `service_deadman` |

Two tags act only when a run names them: `grafana_stack_restart` recreates Grafana's containers, `grafana_alert_status` reports its alerts.

## Layout

- `playbooks/site.yml`: every play of the group. One app: `--tags <tag>`.
- `playbooks/upgrade.yml`: upgrades the packages of our guests one after another and stops at the first that fails.
- `playbooks/rotate-langfuse-redis.yml`: renews the password of Langfuse's Redis. Its first run only stores the one in use.
- `playbooks/status-post.yml`: posts one report of `playbooks/vars/status-posts.yml` to the chat channel, chosen with `-e status_post=<id>`.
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

Cribl Stream restarts when a run changes it. A restart loses no trace file: Cribl uploads the open ones when it stops, so no copy is needed before a run.

Before Langfuse changes, the run stops if the login, the model registry, the S3 values or the request limit of the object store is missing.
It then prints the names of the settings that change in the compose file, never a value.

`playbooks/sync-cribl-dispensary.yml` copies every pack in the public Cribl Packs Dispensary to the object store.
It is not part of `site.yml`, and nothing installs packs from that copy.

A run reads these environment variables:

- `BAO_ADDR`, `BAO_CACERT`, `BAO_TOKEN`
- `OPENBAO_APPROLE_APPS_ROLE_ID` and `_SECRET_ID`; for Cribl Edge, Cribl Stream, Prometheus and Langfuse also those of `LOCAL_LLM`,
  for Stream those of `CLICKHOUSE_INGEST`
- the same pair of `MONITORING` for ntfy, the status page and the watchdog; for ntfy also that of `NTFY`
- the same pair of `CLICKHOUSE` and `CLICKHOUSE_WALL` for ClickHouse
- the same pair of `CLICKHOUSE_WALL` for the wall, and `WALL_REPO_GRAPH_REPO` (owner/name) for its repository graph
- `OPENBAO_SEED_WRITER_TOKEN` for the renewal of Langfuse's Redis password
- the same pair of `SEMAPHORE`, and `CRIBL_DISPENSARY_PROXY`, for the Dispensary copy
- `SPLUNK_HEC_TOKEN` and `HEC_NAMESPACE` for Cribl Edge
- `NETMON_HEC_TOKEN`, only if the event input asks for a token
- `PROXMOX_SUBDOMAIN`, `SPLUNK_HEC_TOKEN`, `GRAFANA_ALERT_SLACK_BOT_TOKEN`, `GRAFANA_ALERT_SLACK_CRITICAL_CHANNEL_ID` for Grafana
- `S3_ENDPOINT`, `S3_ACCESS_KEY`, `S3_SECRET_KEY` for the network names in Cribl Stream
- `PROXMOX_SSH_KEY_PATH`, `TOFU_INVENTORY_PATH`, `TOFU_INVENTORY_S3_URI`

## Change it

Open a pull request against `main`. A change to a role belongs in its collection, a change to a value belongs here.

## Validate

```sh
nix develop --command env TOFU_INVENTORY_PATH="$PWD/tests/fixtures/inventory.json" PROXMOX_SUBDOMAIN=apps.example.test \
  sh -c 'ansible-playbook tests/verify_inventory.yml && ansible-playbook tests/verify_llm_observability.yml'
nix develop --command env PROXMOX_SUBDOMAIN=example.invalid \
  sh -c 'for t in tests/template_render/verify/*.yml; do ansible-playbook -c local "$t" -e render_tmp=/tmp || exit 1; done'
nix develop --command pre-commit run --all-files
```
