"""The renewal of Langfuse's Redis password: a check run changes nothing and no run shows a value."""

import json
import os
import re
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK = ROOT / "playbooks/rotate-langfuse-redis.yml"
LIVE = {"redis_auth": "live-redis-password-value-1"}
OTHER = {"redis_auth": "other-redis-password-value-2"}
TOKEN = "fixture-writer-token"


def store(secret, writes):
    """Stands in for the store: health, the token's identity, one secret."""

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            del format, args

        def answer(self, status, body):
            raw = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if self.path.startswith("/v1/sys/health"):
                self.answer(200, {"sealed": False})
            elif self.path == "/v1/auth/token/lookup-self":
                policies = ["default", "ansible-converge"]
                self.answer(200, {"data": {"policies": policies, "renewable": False, "orphan": True, "ttl": 600}})
            elif secret:
                self.answer(200, {"data": {"data": secret, "metadata": {"version": 1}}})
            else:
                self.answer(404, {"errors": []})

        def do_POST(self):
            writes.append(self.path)
            self.answer(500, {})

    return ThreadingHTTPServer(("127.0.0.1", 0), Handler)


@pytest.mark.parametrize(
    ("stored", "report"),
    [(None, "first run"), (LIVE, "new password made"), (OTHER, "stored password brought")],
    ids=["nothing-stored", "same-password-stored", "stopped-run"],
)
def test_check_run_changes_nothing_and_shows_no_value(tmp_path, stored, report):
    worker = {"environment": {"REDIS_AUTH": LIVE["redis_auth"]}}
    compose = tmp_path / "docker-compose.yml"
    compose.write_text(yaml.safe_dump({"services": {"langfuse-worker": worker}}))
    before = compose.read_bytes()
    guest = {"ansible_connection": "local", "ansible_python_interpreter": sys.executable}
    inventory = tmp_path / "hosts.yml"
    inventory.write_text(yaml.safe_dump({"langfuse_group": {"hosts": {"langfuse-test": guest}}}))
    variables = {
        "ansible_become": False,
        "rotate_langfuse_data_dir": str(tmp_path),
    }

    writes = []
    server = store(stored, writes)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        run = subprocess.run(
            ["ansible-playbook", "-i", inventory, PLAYBOOK, "--check", "--diff", "-vvv", "-e", json.dumps(variables)],
            cwd=ROOT,
            env=os.environ
            | {
                "SECRET_STORE_ADDR": f"http://127.0.0.1:{server.server_port}",
                "OPENBAO_SEED_WRITER_TOKEN": TOKEN,
                "TOFU_INVENTORY_PATH": str(ROOT / "tests/fixtures/inventory.json"),
            },
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    finally:
        server.shutdown()

    output = run.stdout + run.stderr
    shown = [value for value in [*LIVE.values(), *OTHER.values(), TOKEN] if value in output]
    assert not shown
    assert run.returncode == 0, output[-4000:]
    assert f"Check run, nothing changed. A real run: {report}" in output
    assert not writes
    assert compose.read_bytes() == before


def test_only_the_report_shows_its_output():
    [play] = [play for play in yaml.safe_load(PLAYBOOK.read_text()) if play.get("hosts") == "langfuse_group"]
    assert play["no_log"] is True

    def shown(tasks):
        for task in tasks:
            yield from shown(task.get("block", []))
            if task.get("no_log", True) is not True:
                yield task["name"]

    assert list(shown(play["tasks"])) == ["Report what the run did"]


@pytest.mark.parametrize(
    ("line", "found"),
    [('requirepass "a+b/c="\n', ["a+b/c="]), ("requirepass a+b/c=\n", ["a+b/c="]), ("# requirepass a\n", []), ("", [])],
)
def test_the_password_line_of_redis_is_read_exactly(line, found):
    pattern = re.search(r"regex_findall\('(.+?)', true\)", PLAYBOOK.read_text())[1]
    assert re.findall(pattern, f"maxmemory 1gb\n{line}save 60 1\n", re.MULTILINE) == found
