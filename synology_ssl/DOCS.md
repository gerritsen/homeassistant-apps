# Let's Encrypt for Synology

Get Let's Encrypt certificates through acme.sh and deploy them to Synology DSM. The image is published privately in GitHub Container Registry.

## Install

1. Add [Gerritsen Home Assistant Apps](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fgerritsen%2Fhomeassistant-apps) to Home Assistant.
2. In the app store menu under **Registries**, use your existing `ghcr.io` entry. If you need to add one, enter your GitHub username and a classic personal access token with `read:packages` for an account that can access the image. [GitHub Container Registry authentication](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-to-the-container-registry)
3. Install **Let's Encrypt for Synology** from **Gerritsen Home Assistant Apps**, then open its **Configuration** tab.

## Move from the local app

Home Assistant assigns the catalog installation its own app ID and data directory. Back up the local app before switching. Copy its options from **Configuration → Edit in YAML** into the catalog app's Configuration tab.

To reuse the existing certificates and ACME account, copy the `acme.sh` directory between the two private app data directories on the Home Assistant host while both apps are stopped. On Home Assistant OS, the directories are under `/mnt/data/supervisor/apps/data`. Use the app IDs shown by `ha apps list`. With a fresh data directory, the first start requests new certificates.

Start the catalog app and look for `Certificate deployed to Synology DSM` for each domain in **Logs**. Point the existing renewal automation at the catalog app and turn off automatic startup for the local app once the new deployment is verified.

## Configure

Use a DSM administrator account. In DSM, open **Personal → Security** and set up **Verification code (OTP)**. Enter its Base32 setup key in `synologyTotpSecret`. If you already use OTP and no longer have its setup key, enroll OTP again for that account and update your authenticator. With OTP configured, the app generates a fresh code for each DSM login and ignores the remembered device ID. [Synology OTP setup](https://kb.synology.com/en-global/DSM/help/DSM/SecureSignIn/2factor_authentication?version=7)

```yaml
cloudflareToken: "YOUR_CLOUDFLARE_API_TOKEN"
certDns: dns_cf
certDomainDms: synology.example.com
certDomainDrive: drive.example.com
synologyHost: "192.0.2.10"
synologyScheme: http
synologyPort: "5000"
synologyUsername: "YOUR_DSM_ADMIN_USERNAME"
synologyPassword: "YOUR_DSM_PASSWORD"
synologyTotpSecret: "YOUR_DSM_OTP_SETUP_KEY"
synologyCertificateDms: "DSM certificate"
synologyCertificateDrive: "Drive certificate"
synologyCreateCertificate: false
synologyInsecure: false
```

- Set the certificate descriptions to match the entries in **DSM → Control Panel → Security → Certificate**. Remove the Drive options if you only deploy one certificate. Set `synologyCreateCertificate: true` to allow creating a missing entry.
- The port defaults to 5000 for HTTP and 5001 for HTTPS. With HTTPS, use a hostname that matches the certificate DSM is serving. `synologyInsecure: true` skips certificate verification for requests to DSM.
- For `dns_cf`, scope the token to your zone with **Zone → DNS → Edit** and **Zone → Zone → Read**. Set `cloudflareAccountId` or `cloudflareZoneId` if you need to narrow the zone lookup. A configured zone ID must cover both domains. [Cloudflare token permissions](https://developers.cloudflare.com/fundamentals/api/reference/permissions/)
- `synologyDeviceName` defaults to `CertRenewal`. `synologyDeviceId` is available for existing trusted-device configurations. `acmeEmail` optionally supplies the Let's Encrypt account email.

The app runs once each time it starts. When renewal is too early it deploys the current certificate. With OTP and two certificates it may wait about 30 seconds before the second login.
