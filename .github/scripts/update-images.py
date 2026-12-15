import argparse
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
from tempfile import TemporaryDirectory


APPS = {
    "ai_usage_budget": "homeassistant-ai-usage",
    "dot_net": "homeassistant-dotnet-app",
    "plan_sharer": "homeassistant-plan-sharer",
    "portforwarder": "homeassistant-portforwarder",
    "synology_ssl": "homeassistant-letsencrypt-synology",
    "waiting_info_mcp": "homeassistant-waiting.info-mcp",
}
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
VERSION_LINE = re.compile(rf'^version: (?P<quote>"?)(?P<version>{VERSION})(?P=quote)$', re.M)
GITHUB_HOST_KEY = "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl"


def version_key(version):
    return tuple(map(int, version.split(".")))


def read_manifest(app):
    path = Path(app) / "config.yaml"
    text = path.read_text(encoding="utf-8")
    versions = list(VERSION_LINE.finditer(text))
    expected_image = f"image: ghcr.io/gerritsen/{APPS[app]}"
    if len(versions) != 1 or text.splitlines().count(expected_image) != 1:
        raise ValueError(f"Unexpected version or image in {path}")
    return path, text, versions[0]


def published_versions(repo, private_key):
    with TemporaryDirectory() as temporary:
        key = Path(temporary) / "key"
        hosts = Path(temporary) / "known_hosts"
        key.touch(mode=0o600)
        key.write_bytes((private_key.strip() + "\n").encode("ascii"))
        hosts.write_text(GITHUB_HOST_KEY + "\n", encoding="ascii")
        ssh = shlex.join([
            "ssh", "-i", key.as_posix(), "-o", "IdentitiesOnly=yes", "-o", "BatchMode=yes",
            "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=10",
            "-o", "StrictHostKeyChecking=yes", "-o", f"UserKnownHostsFile={hosts.as_posix()}",
        ])
        tags = subprocess.check_output([
            "git", "-c", f"core.sshCommand={ssh}", "ls-remote", "--refs", "--tags",
            f"git@github.com:gerritsen/{repo}.git", "refs/tags/published/*",
        ], text=True, timeout=60)
    for line in tags.splitlines():
        _, ref = line.split("\t", 1)
        match = re.fullmatch(rf"refs/tags/published/({VERSION})", ref)
        if match:
            yield match[1]


def discover(readers):
    updates = {}
    for app, repo in APPS.items():
        _, _, match = read_manifest(app)
        current = match["version"]
        newest = max(published_versions(repo, readers[repo]), key=version_key, default=current)
        if version_key(newest) > version_key(current):
            updates[app] = newest
    return updates


def apply(updates):
    changes = {}
    for app, version in updates.items():
        if app not in APPS or not re.fullmatch(VERSION, version):
            raise ValueError(f"Unexpected update for {app}: {version}")
        path, text, match = read_manifest(app)
        if version_key(version) > version_key(match["version"]):
            changes[path] = text[:match.start("version")] + version + text[match.end("version"):]

    for path, text in changes.items():
        path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["discover", "apply"])
    args = parser.parse_args()
    if args.command == "discover":
        readers = json.loads(os.environ["APP_RELEASE_READER"])
        print(json.dumps(discover(readers), separators=(",", ":")))
    else:
        apply(json.loads(os.environ["UPDATES"]))
