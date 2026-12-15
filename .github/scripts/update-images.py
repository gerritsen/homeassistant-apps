import argparse
import json
import os
from pathlib import Path
import re
import subprocess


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


def published_versions(repo):
    endpoint = (
        f"repos/gerritsen/{repo}/actions/workflows/publish.yml/runs"
        "?event=push&status=success&per_page=100"
    )
    tags = subprocess.check_output(
        ["gh", "api", "--paginate", endpoint, "--jq", ".workflow_runs[].head_branch"],
        text=True,
    )
    for tag in tags.splitlines():
        if re.fullmatch(rf"v{VERSION}", tag):
            yield tag[1:]


def discover():
    updates = {}
    for app, repo in APPS.items():
        _, _, match = read_manifest(app)
        current = match["version"]
        newest = max(published_versions(repo), key=version_key, default=current)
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
        print(json.dumps(discover(), separators=(",", ":")))
    else:
        apply(json.loads(os.environ["UPDATES"]))
