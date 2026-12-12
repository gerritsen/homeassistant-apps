# Plan Sharer

Browse HTML plans and conversations through Home Assistant Ingress or a dedicated Tailscale node. The app supports PDF export and persistent share links.

Configure the private GHCR registry as described in the [catalog](../README.md). Set an upload API key, start the app and follow the Tailscale login link in its logs. Leave the direct port disabled unless needed. Anyone who can reach the app can browse its library.

When moving from a local app, back it up first. The catalog install has separate storage. Stop the old instance before transferring options and /data, including uploads and Tailscale state. Verify existing links before removing the old app.
