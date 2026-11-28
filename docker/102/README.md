# LXC 102 — Arr stack

LXC 102 groups media discovery, download hand-off, subtitle, audiobook, and
book-management services that operate on the shared libraries.

## LXC definition

The Proxmox definition is [`iac/102.tf`](../../iac/102.tf):

| Property | Value |
| --- | --- |
| Proxmox node | `cave` |
| LXC name | `arr-stack` |
| Privilege | Privileged, nesting enabled |
| CPU / memory / swap | 2 cores / 5 GiB / 2 GiB |
| Network | `vmbr0`, DHCP for IPv4 and IPv6 |
| Root filesystem | `local-lvm`, 32 GiB |

Mounts:

| Host path | LXC path |
| --- | --- |
| `/lake1t/data` | `/mnt/lake1t` |
| `/seagate4t/data` | `/mnt/seagate4t` |

## Active Compose services

The entry point includes the following files:

| Service | Port | Role |
| --- | ---: | --- |
| Prowlarr | `9696` | Indexer manager |
| Radarr | `7878` | Movie automation |
| `swaparr-radarr` | — | Replaces stalled Radarr downloads |
| Sonarr | `8989` | Series automation |
| `swaparr-sonarr` | — | Replaces stalled Sonarr downloads |
| Bazarr | `6767` | Subtitle management |
| FlareSolverr | `8191` | Cloudflare challenge solver |
| Audiobookshelf | `13378` | Audiobook and podcast server |
| Shelfarr | `5056` | Audiobook/ebook automation |
| Grimmory | `6060` | Ebook and audiobook management |
| MariaDB | internal | Grimmory database |
| RomM | `8080` | ROM library and game management |
| `romm-db` | internal | Dedicated RomM MariaDB database |

Shelfarr stages large audiobook uploads at `/rails/tmp/uploads`, backed by
`/mnt/lake1t/shelfarr/tmp-uploads` on the large lake1t dataset. Its database
and application state remain under `/var/lib/cave-appdata/shelfarr/data` on the
LXC root disk. Keep the upload mount in place: staging several audiobooks on
the 32 GiB root disk can fill it and stall other services in LXC 102.

The Compose entry point is `docker-compose.yml`. `bookshelf` and
`lazylibrarian` have Compose files but are commented out and are not active.

### RomM first-time setup

1. Copy [`romm/env.example`](romm/env.example) to the untracked
   `docker/102/romm/.env` and fill its values. Generate three separate secrets
   with `openssl rand -hex 32`.
   `ROMM_DB_PASSWORD` must be the same for RomM and `romm-db`; Compose passes it
   to both. Set at least one metadata provider before scanning.
2. Set `ROMM_LIBRARY_PATH` to an absolute path inside LXC 102. It must be the
   parent of `roms/`, for example `/mnt/lake1t/romm/library` containing
   `roms/snes/game.sfc`. Create the path and its `roms/` directory on the
   underlying storage before starting Compose. Use the existing `/mnt/lake1t`
   or `/mnt/seagate4t` mounts for persistent ROM storage.
3. Create `/var/lib/cave-appdata/romm/{resources,redis-data,assets,config,mariadb}`
   on LXC 102's SSD-backed root disk. These hold cover art, cache, uploads,
   configuration, and the database. Ensure Docker can write to them.
4. Run `docker compose config` and `docker compose up -d romm romm-db` from
   `docker/102`, then open `http://<LXC-102-IP>:8080` to create the first admin
   account. Back up the RomM app data and ROM library together.

RomM uses its embedded Valkey service; the `/redis-data` mount persists its
background-task cache. The [RomM quick start](https://docs.romm.app/latest/getting-started/quick-start/)
and [library layout guide](https://docs.romm.app/latest/getting-started/folder-structure/)
describe scanning and supported platform folder names.

Active service configuration and databases are stored under
`/var/lib/cave-appdata` on the LXC's SSD-backed root disk. The old service
subdirectories on `/mnt/lake1t/cave-server` are retained temporarily for
rollback; they are no longer the active data. Proxmox guest backups include
`/var/lib/cave-appdata`.
Shared libraries use paths below `/mnt/lake1t` and `/mnt/seagate4t`; the exact
container paths are visible in each service Compose file. Radarr and Sonarr
also require `RADARR_API_KEY` and `SONARR_API_KEY` for their Swaparr helpers.

## Operations

Run from this directory inside LXC 102:

```bash
docker compose config
docker compose up -d
docker compose ps
docker compose logs --tail=100 SERVICE
```

Start or stop an optional project only after adding its `include` line to the
entry point. Keep all API keys, database passwords, user IDs, and other
environment values in the untracked `.env` file.
