# TCP Port Forwarder

The app listens on TCP port 3389 on all host IPv4 interfaces. The destination is fixed in the image. There are no configuration options. The forwarder adds no authentication or encryption. Restrict access to trusted clients.

## Install or migrate

1. Add https://github.com/gerritsen/homeassistant-apps to the Home Assistant app store repositories. For a private image, configure ghcr.io under Registries with a GitHub username and a token with read:packages access to the image.
2. Install TCP Port Forwarder from that repository. Before starting it, disable automatic startup and stop the old local forwarder. Keep it installed until you verify the replacement.
3. Start the new app. Check its log for the listener on port 3389. Connect from a trusted client to the Home Assistant host on port 3389 and confirm the intended remote service responds.
4. To roll back, stop the new app and disable its automatic startup. Start the local app again and restore its startup setting.

If the log reports an address already in use, check for another listener on port 3389. If connections are accepted but fail upstream, check that the destination service is reachable from the Home Assistant host.
