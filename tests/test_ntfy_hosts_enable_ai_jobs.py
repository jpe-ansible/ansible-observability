"""The ntfy deployment opts its host group into the ai-jobs publisher."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_ntfy_hosts_enable_the_ai_jobs_publisher():
    group_vars = yaml.safe_load((ROOT / "inventory/group_vars/ntfy_group.yml").read_text(encoding="utf-8"))
    assert group_vars["ntfy_docker_ai_jobs_enabled"] is True
