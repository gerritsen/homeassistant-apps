# Hermes Agent

This app uses the Hermes Agent add-on from [WolframRavenwolf/hermes-ha-addon](https://github.com/WolframRavenwolf/hermes-ha-addon). Its Home Assistant options, ingress, mounts, and port defaults match upstream 1.3.16.

## Publish a version

Run the `build-and-push.ps1` script from the Hermes source checkout. Home Assistant uses `version` in `config.yaml` as the image tag. The catalog currently uses `1.3.16-amd64`, the tag produced by the default amd64 build.

```powershell
docker login ghcr.io --username gerritsen
.\build-and-push.ps1 -GitHubUser gerritsen -Architecture amd64
```

To support ARM64 as well, publish its build and combine both images under the upstream version.

```powershell
.\build-and-push.ps1 -GitHubUser gerritsen -Architecture aarch64

$image = 'ghcr.io/gerritsen/hermes-ha-addon'
$version = '1.3.16'
docker buildx imagetools create `
  --tag "${image}:${version}" `
  "${image}:${version}-amd64" "${image}:${version}-aarch64"
docker buildx imagetools inspect "${image}:${version}"
```

Confirm the manifest includes `linux/amd64` and `linux/arm64`. Then set `version` to `1.3.16` and add `aarch64` under `arch` in `config.yaml`.

## Migrate the existing Home Assistant installation

1. Check the installed version on the old Hermes app's **Info** tab. Use the same upstream version for the first cutover when possible. Install Hermes from **Gerritsen Home Assistant Apps**, turn off **Start on boot**, and leave it stopped. Home Assistant assigns a new ID when the repository changes, even when both apps use the same slug.
2. Record the old app's **Configuration** options and **Network** port mappings. Copy them to the new app through its **Configuration** tab. Also record **Start on boot**, **Watchdog**, **Auto update**, and **Show in sidebar** so you can set them on the new app after it works. Keep the options and credentials on Home Assistant.
3. Turn off Start on boot and Watchdog on the old app, stop it, and create a Home Assistant backup that includes that app. Keep the old app and repository installed for rollback. Stopping Hermes before backup and copy lets its databases finish writing.
4. From a Linux Home Assistant terminal with access to `/addon_configs`, copy the complete old config directory, including hidden files. If your terminal maps the folders to `/app_configs`, use that path. On the HAOS host console the path is `/mnt/data/supervisor/addon_configs`. Confirm both apps are installed and stopped and check their full IDs first. The IDs below apply to the two GitHub URLs in this repository.

   ```sh
   (
     set -eu
     root=/addon_configs
     old="$root/0a6523c6_hermes_agent"
     new="$root/44630b17_hermes_agent"

     if [ ! -d "$old" ] || [ -L "$old" ] || [ -L "$new" ]; then
       echo 'Check the app IDs and config paths before copying.' >&2
       exit 1
     fi
     if [ -z "$(ls -A "$old")" ]; then
       echo 'The old directory is empty.' >&2
       exit 1
     fi
     if [ -e "$new" ] && { [ ! -d "$new" ] || [ -n "$(ls -A "$new")" ]; }; then
       echo 'The destination must be empty.' >&2
       exit 1
     fi

     staging=$(mktemp -d "$root/.hermes-migration.XXXXXX")
     trap 'rm -rf -- "$staging"' EXIT
     cp -a -- "$old/." "$staging/"
     mv -T -- "$staging" "$new"
     trap - EXIT
   )
   ```

   This copies Hermes profiles, sessions, memories, skills, credentials, and the retained source checkout. The app reads its options from `/data/options.json`, which Supervisor regenerates from the new app's saved configuration. `/share` and `/media` are shared by both installations already.

5. Start the new app. Check its logs, open Hermes through the Home Assistant sidebar, and verify your profiles, history, and configured gateways. Update any automations or clients that reference the old app ID, internal hostname, or ingress URL. Reapply the app controls you recorded after verification.

If the cutover fails, stop the new app and restart the old one with its original controls. Once you have verified the new app and its backup, you can uninstall the old app and remove its upstream repository.
