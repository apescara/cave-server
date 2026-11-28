# LXC 104 — Service portal

LXC 104 provides the local service dashboard and shared-storage browser.
Guest metrics are available through Home Assistant VM 201 and its Proxmox
integration.

## LXC definition

The Proxmox definition is [`iac/104.tf`](../../iac/104.tf):

| Property | Value |
| --- | --- |
| Proxmox node | `cave` |
| LXC name | `monitoring` |
| Privilege | Privileged, nesting enabled |
| CPU / memory / swap | 1 core / 768 MiB / 512 MiB |
| Network | `vmbr0`, DHCP for IPv4 and IPv6 |
| Root filesystem | `local-lvm`, 8 GiB |

Mounts:

| Host path | LXC path |
| --- | --- |
| `/lake1t/data` | `/mnt/lake1t` |
| `/seagate4t/data` | `/mnt/seagate4t` |

## Active Compose services

| Service | Port | Role |
| --- | ---: | --- |
| Homarr | `7575` | Service dashboard |
| File Browser | `58080` | Browser for both shared data mounts |
| Obsidian CouchDB | `5984` on `192.168.100.92` | [Self-hosted LiveSync](obsidian/README.md) for Macs and Android |
| Dashdot | `3001` | Optional host dashboard; currently disabled |

Homarr mounts `/var/run/docker.sock` and can see containers in this LXC.
Homarr stores app data at
`/var/lib/cave-appdata/homarr/appdata`. File Browser stores its database and
config at `/var/lib/cave-appdata/filebrowser/`, and exposes the lake and seagate
mounts read/write through `/srv`.

Homarr's Docker socket only shows containers inside LXC 104. The server-wide
guest status and resource panel lives in Home Assistant VM 201; see
[`HOME_ASSISTANT_PANEL.md`](../../HOME_ASSISTANT_PANEL.md).

## Operations

Run from this directory inside LXC 104:

```bash
docker compose config
docker compose up -d
docker compose ps
docker compose logs --tail=100 SERVICE
```

Dashdot and Watchtower Compose files are available for reference but are not
included by the current entry point.
