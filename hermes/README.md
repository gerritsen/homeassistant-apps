# Hermes HA Lite

This catalog entry installs the prebuilt amd64 image from GHCR. See the [setup guide](DOCS.md) for dashboard login and backup details.

## Switching from Hermes Agent

Lite replaces the previous listing. Its new slug creates a separate app with private storage. Your previous app data and settings are not imported automatically. Back up the old app and keep it installed until you have verified your data. Stop its gateway and disable start on boot before running Lite with the same accounts or scheduled jobs.

## Updating the catalog

The separate Hermes HA Lite build repository publishes versioned images. Verify the new tag in GHCR before updating the version in [config.yaml](config.yaml) and the [catalog table](../README.md). Home Assistant uses the manifest version as the image tag.

The app icon is retained from [WolframRavenwolf/hermes-ha-addon](https://github.com/WolframRavenwolf/hermes-ha-addon) under its [MIT license](LICENSE).
