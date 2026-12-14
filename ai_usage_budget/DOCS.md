# AI Usage Budget Home Assistant app

This app runs the AI Usage Budget dashboard inside Home Assistant OS. Open it
from the app page using **Open Web UI** or the sidebar panel. Ingress supplies
the Home Assistant access boundary; the app's administrator password still
protects provider connection actions.

Set an administrator password before starting the app. Provider credentials
are created through the dashboard's provider authentication page and are kept
in the app's persistent `/data` volume.

The app supports `amd64`. Claude usage uses Anthropic's undocumented
subscription usage endpoint and is intended for private use. Claude is always
available; connect it from the provider authentication page.

## Compact display

At 1080 x 480 the top-right countdown shows the dashboard connection.
Green means connected, amber means reconnecting and red dashes mean offline.
Open the dashboard in a taller window to see **Authenticate providers**.

## Gemini limits through Google Antigravity

Open **Authenticate providers**, sign in as administrator and choose
**Sign in with Google** under **Google Antigravity**. Open the provider link
and paste the code or callback URL back into the masked field. Use a personal
Google account. The bundled Antigravity CLI reads Gemini limits every five
minutes after sign-in. **Disconnect** removes the local sign-in and its
quota-reading copy. It leaves the Google account grant in place.

## Backups

Home Assistant skips the unpacked Copilot CLI and Codex plugin downloads.
The app keeps new Copilot runtime files in the container. Codex still uses
its plugin directories under `/data/openai`. Existing files stay on disk.
After a restore, the CLIs may need to download or unpack files again.
Backups still contain provider credentials and should be kept private.

## Tailscale access

Enable **Enable Tailscale** in the app configuration and restart the app. Open
the browser login link in the app logs and sign in to your Tailscale account.
If prompted, follow the second link to enable HTTPS/Serve for your tailnet.
The logs then show the dashboard's `https://ai-usage-budget.<tailnet>.ts.net`
address. Use that address from a device connected to your tailnet. Tailnet
access rules control who can connect; the app administrator password still
protects provider connection actions. Ingress continues to work during setup.

If you removed the device in the Tailscale admin console, restart this app
and check the logs for a login link. If no link appears, use Home Assistant
ingress to increase **Tailscale login request** by one (for example, from
0 to 1), save, and restart. Open the new link in the logs and leave the
number unchanged. Each new request forces sign-in once and can interrupt
tailnet access. Keep the link private. No provider credentials need to be
deleted. When migrating, stop the old app and disable its automatic startup
before pairing this one. You can reuse the original hostname once the old device is removed.

Tailscale runs inside this container in userspace mode without host networking,
a TUN device, or additional network privileges. Serve proxies only to this
dashboard on container-local port 8099. Subnet routing, exit-node advertising,
Tailscale SSH, and tailnet DNS/route acceptance are disabled. Home Assistant
is not published through this node. Funnel is not enabled.

The device identity persists in `/data/tailscale` across updates and restarts.
Disabling Tailscale and restarting stops tailnet access without deleting the
identity. Backups contain that identity; avoid running a restored copy and the
original simultaneously. Remove the device from the Tailscale admin console
to revoke its membership. For standalone Docker, set `TAILSCALE_ENABLED=true`
and optionally `TAILSCALE_HOSTNAME`; Serve targets port 8080 instead.
