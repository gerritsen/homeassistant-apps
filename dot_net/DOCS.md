# Home Assistant .NET

Add https://github.com/gerritsen/homeassistant-apps to the Home Assistant app repositories. Under Registries, configure ghcr.io with a GitHub username and a classic token with read:packages access to the private image. Install Home Assistant .NET.

The local app and catalog app are separate installations. Stop the local app and disable its start on boot before starting this one on the same port. To roll back, stop the catalog app and restart the local app.

Keep TCP port 9999 accessible only to trusted devices. Requests are unauthenticated and each GET toggles a light, including retries. Keep the existing Shelly URLs if the host and port are unchanged.

| GET path | Action |
| --- | --- |
| /Shelly/bedroom | Toggle the bedroom light |
| /Shelly/djroom | Toggle the DJ room light |
| /Shelly/gangboven | Toggle the upstairs hallway light |
| /health | Check the HTTP server without changing lights |

Supervisor supplies the API token automatically. No app options are required.
