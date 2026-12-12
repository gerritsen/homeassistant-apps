# AI Usage Budget

An amd64 dashboard for Codex, Claude, Gemini and GitHub Copilot usage.

Add the [catalog](../README.md) and configure GHCR access with a GitHub account
that can read the private image. Install AI Usage Budget, set an administrator
password and start the app. See [configuration and access](DOCS.md).

## Switching from a local installation

Back up the local app and record its options. Stop it and disable automatic
startup before starting this copy. Both use port 8099 by default. The catalog
installation has its own data volume. Enter your options again and reconnect
providers and optional Tailscale. Keep the old app stopped until you have
verified the dashboard and provider connections.
