# Obsidian Self-hosted LiveSync

CouchDB runs in LXC 104 for Obsidian on macOS and Android. This is the community
Self-hosted LiveSync plugin, not the paid Obsidian Sync service.

## Connection

- Public URL: `https://obsidian.dacave.org`
- Cloudflare Tunnel origin: `http://192.168.100.92:5984`
- Database: `obsidian`
- Vault username: `obsidian`
- Vault password: local `.env.client` in this directory (not committed).
- Administrator credentials: local `.env` (not used on devices).

The Cloudflare route must be created in the existing tunnel's dashboard:
Networking > Tunnels > existing tunnel > Routes > Add route > Published application.
Use hostname `obsidian.dacave.org`, service HTTP, URL `192.168.100.92:5984`, and
leave path blank. Clients use HTTPS; HTTP is only the LAN hop to the tunnel.
Do not place an interactive Cloudflare Access login in front of the sync API.
Reserve LXC 104's DHCP address (`192.168.100.92`) in the router; the Compose port
binding and tunnel origin both depend on this address.

## First Mac

1. Install Obsidian and create a local vault named `Cave Notes`, outside iCloud,
   Dropbox, or any other synced folder.
2. Settings > Community plugins: enable community plugins, browse for
   **Self-hosted LiveSync**, install and enable it.
3. Configure a CouchDB connection using the URL, database and vault login above.
   The dedicated user can manage this database but cannot change server settings;
   the server is already provisioned, so do not run administrator-only server fixes.
4. Enable end-to-end encryption and choose a strong passphrase. Keep it in your
   password manager: the server cannot recover it. Use the same encryption
   settings on every device.
5. Select LiveSync for continuous sync while Obsidian is open.
6. Create a test note and wait until synchronization finishes.
7. Export a Setup URI through the plugin's setup tools. Treat it as a credential
   and protect it with a separate passphrase when prompted.

## Android and additional Macs

Create an empty local `Cave Notes` vault, install/enable Self-hosted LiveSync,
then import the first device's Setup URI. For an empty device, use the existing
remote data rather than replacing/resetting the remote database. Verify that the
test note appears, edit it, and check the edit on the first Mac. Keep Obsidian
open until sync completes before switching devices; background syncing is not
assumed on Android. Do not enable a second sync service on this vault.

## Deployment and maintenance

Run Compose from `/mnt/lake1t/cave-server/docker/104` inside LXC 104:

```bash
docker compose config --quiet
docker compose up -d obsidian
docker compose ps obsidian
```

The image is pinned to CouchDB 3.5.3. Data is stored at
`/var/lib/cave-appdata/obsidian/data`; writable configuration is stored at
`/var/lib/cave-appdata/obsidian/etc`. The container has a 256 MiB memory ceiling.
Monitor free space on LXC 104's 8 GiB root disk as attachments accumulate.

To initialize a replacement guest, create both directories with ownership
5984:5984, install `livesync.ini` as `etc/10-livesync.ini`, and restore `.env` and
`.env.client`. For a new installation, copy `.env.example` to `.env`, generate
unique random passwords, and create `.env.client` with `USERNAME=obsidian`,
`PASSWORD=<random vault password>`, and `DATABASE=obsidian`. Keep both files mode
0600 and owned by the guest root user. LXC 104 is currently unprivileged: guest
root maps to host UID/GID 100000. Restore data before starting for recovery;
for an empty deployment, start the service and run `python3 obsidian/provision.py`
inside LXC 104. Provisioning is rerunnable and creates/updates only the configured
user, database, and database permissions.

The daily Proxmox guest backup includes data and runtime configuration under
`/var/lib/cave-appdata/obsidian`. The critical-data repository backup includes the
untracked credential files. The first scheduled backup after installation must
complete before these new files have a backup. Restore the guest or recover its
Obsidian app-data directory with the service stopped. Also keep the client-side
encryption passphrase and a periodic export of the plaintext vault separately.

## References

- https://github.com/vrtmrz/obsidian-livesync/blob/main/docs/quick_setup.md
- https://developers.cloudflare.com/tunnel/get-started/
- https://docs.couchdb.org/en/stable/setup/single-node.html
