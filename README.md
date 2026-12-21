<img src="assets/icon.svg" width="64" height="64" alt="">

# homeassistant-apps

Home Assistant app definitions for prebuilt images published to GitHub Container Registry.

| App | Image |
| --- | --- |
| [AI Usage Budget](ai_usage_budget/README.md) | `ghcr.io/gerritsen/homeassistant-ai-usage` |
| [Hermes HA Lite](hermes/README.md) | `ghcr.io/gerritsen/hermes-ha-lite:1.0.8-1` |
| [Home Assistant .NET](dot_net/README.md) | `ghcr.io/gerritsen/homeassistant-dotnet-app` |
| [Let's Encrypt for Synology](synology_ssl/README.md) | `ghcr.io/gerritsen/homeassistant-letsencrypt-synology` |
| [Plan Sharer](plan_sharer/README.md) | `ghcr.io/gerritsen/homeassistant-plan-sharer` |
| [TCP Port Forwarder](portforwarder/README.md) | `ghcr.io/gerritsen/homeassistant-portforwarder` |
| [Waiting.info MCP](waiting_info_mcp/README.md) | `ghcr.io/gerritsen/homeassistant-waiting.info-mcp` |

[Add this repository to Home Assistant](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fgerritsen%2Fhomeassistant-apps), or add `https://github.com/gerritsen/homeassistant-apps` under **Settings → Apps → Install app → ⋮ → Repositories**.

For a private image package, open **Settings → Apps → Install app → ⋮ → Registries** and add `ghcr.io` with your GitHub username and a classic personal access token that has `read:packages`.

The [catalog update workflow](.github/workflows/hermes-update.yml) checks for published Hermes HA Lite releases and successful tagged image builds from the other six app publishers at 00:00, 06:00, 12:00, and 18:00 Amsterdam time. It advances the catalog versions and can also be run manually from Actions.

The six app publishers create `published/<version>` tags after successful image checks. The `APP_RELEASE_READER` Actions secret is a JSON object mapping each source repository name in the [update script](.github/scripts/update-images.py) to its read-only SSH deploy key.
