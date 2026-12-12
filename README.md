<img src="assets/icon.svg" width="64" height="64" alt="">

# homeassistant-apps

Home Assistant app definitions for prebuilt images published to GitHub Container Registry.

| App | Image |
| --- | --- |
| [AI Usage Budget](ai_usage_budget/README.md) | `ghcr.io/gerritsen/homeassistant-ai-usage` |
| [Hermes HA Lite](hermes/README.md) | `ghcr.io/gerritsen/hermes-ha-lite:1.0.2-3` |
| [Home Assistant .NET](dot_net/README.md) | `ghcr.io/gerritsen/homeassistant-dotnet-app` |
| [Let's Encrypt for Synology](synology_ssl/README.md) | `ghcr.io/gerritsen/homeassistant-letsencrypt-synology` |
| [Plan Sharer](plan_sharer/README.md) | `ghcr.io/gerritsen/homeassistant-plan-sharer` |
| [TCP Port Forwarder](portforwarder/README.md) | `ghcr.io/gerritsen/homeassistant-portforwarder` |
| [Waiting.info MCP](waiting_info_mcp/README.md) | `ghcr.io/gerritsen/homeassistant-waiting.info-mcp` |

[Add this repository to Home Assistant](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fgerritsen%2Fhomeassistant-apps), or add `https://github.com/gerritsen/homeassistant-apps` under **Settings → Apps → Install app → ⋮ → Repositories**.

For a private image package, open **Settings → Apps → Install app → ⋮ → Registries** and add `ghcr.io` with your GitHub username and a classic personal access token that has `read:packages`.
