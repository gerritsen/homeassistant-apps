# Hermes HA Lite

This catalog entry installs the prebuilt amd64 image from GHCR. See the [setup guide](DOCS.md) for dashboard login and backup details.

## Switching from Hermes Agent

Lite replaces the previous listing. Its new slug creates a separate app with a dedicated configuration folder. Your previous app data and settings are not imported automatically. Back up the old app and keep it installed until you have verified your data. Stop its gateway and disable start on boot before running Lite with the same accounts or scheduled jobs.

For a first import, keep both apps stopped and use the Samba app configuration share. Copy the native Hermes configuration, credentials, databases, memories, skills, sessions and scheduled jobs into the empty Lite `.hermes` folder. Omit the old runtime, caches, logs, locks and PID files. Check that the copied credentials are still valid and review scheduled jobs before enabling start on boot. See [storage and recovery](DOCS.md#storage-and-recovery).

## Updating the catalog

The [update workflow](../.github/workflows/hermes-update.yml) checks published
Hermes HA Lite tags hourly or on manual dispatch. The discovery job uses
the read-only `HERMES_RELEASE_READER` deploy key. A separate job uses this
repository's Actions token to commit a newer image directly to main, updating
the manifest and catalog table together. The workflow never downgrades a version
or force-pushes. Home Assistant installation remains separate.

The app icon is retained from [WolframRavenwolf/hermes-ha-addon](https://github.com/WolframRavenwolf/hermes-ha-addon) under its [MIT license](LICENSE).
