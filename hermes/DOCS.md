# Set up Hermes HA Lite

1. Open the app's **Configuration** tab. Set **dashboard_password** to a unique password of at least 12 characters and save.
2. Start the app. The first boot may take several minutes while Hermes prepares its default plugins.
3. Select **Open Web UI** and sign in as **hermes** with the password above. Use an administrator account in Home Assistant.
4. Choose a provider and model in the Hermes dashboard, supply the provider credentials, and send a test message. The default gateway starts on first boot. Hermes remembers if you stop it.

The Webapp is available through Supervisor ingress only. No host ports, Home Assistant API token or shared host directories are requested. Anyone with Webapp access can operate the agent and its tools. Use a protected Home Assistant connection. To change the password, edit the app configuration and restart.

## Upgrading from 1.0.2-2

Version 1.0.2-3 switches to the Webapp served by the default Hermes gateway. Keep the same password and data folder. Make sure the default gateway is running before upgrading. If it was deliberately stopped, start it from the previous dashboard first. The Webapp is unavailable while the gateway is down.

Lite manages the default profile's `webapp.enabled`, `webapp.host`, `webapp.port` and `webapp.public_url` settings on startup. Open the Webapp through Home Assistant. The internal proxy address is only for communication inside the app.

## Storage and recovery

From version 1.0.2-2, Hermes uses `/config/.hermes` in the app's own configuration folder. With Samba enabled this is `app_configs/<repository-id>_hermes_ha_lite/.hermes` (also available under `addon_configs`). Enable hidden files to see it. Anyone with share access may read credentials or change agent behavior. Restrict access to trusted administrators and stop the app before copying files.

Supervisor keeps the Webapp password in its private options. Credentials supplied through the old app's options may need to be entered again. If Lite detects an existing private home from version 1.0.2-1, it stops without moving or merging it. Restore the earlier release and export that home before switching storage.

 Home Assistant backups retain the native configuration, .env, provider credentials, memories, skills, sessions, databases, profiles, workspace and installed plugin files. Protect backups as secrets. Files outside this directory, including the container user's home at `/opt/data`, are disposable.

The manifest excludes Hermes caches (including audio and image caches), logs, temporary files and dependency generations from backups. Keep important attachments in the workspace. Excluded files can still use live disk space. Session history, workspaces, plugin data and Hermes configuration snapshots can still grow.

After restoring an app backup, allow network access for plugin and dependency downloads. Check your model, sessions and gateway before resuming automation. Optional tools may need reinstalling. Leave automatic updates disabled in Home Assistant to review each new release before installation.
