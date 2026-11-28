# Graph Report - cave-server  (2026-11-07)

## Corpus Check
- 32 files · ~12,221 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 7, .example 2, .ini 1)

## Summary
- 153 nodes · 154 edges · 26 communities (14 shown, 12 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 3 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `49547d70`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Cave server architecture
- update-images.sh
- Repository operational architecture
- radarr
- move-anime-seasons.sh
- docker/102 Compose project
- docker/101 Compose project
- immich-server
- provision.py
- fix-perms.sh
- Manual Docker image updates
- Bookshelf service
- prowlarr
- dashdot
- homearr
- watchtower
- immich-machine-learning
- seanime
- LXC 105 — Immich
- Migration plan VM 200 to multi-LXC architecture
- Obsidian Self-hosted LiveSync
- Terraform module: iac
- AGENTS.md
- backup-critical-data.sh
- LXC 102 — Arr stack
- PLANTA.md

## God Nodes (most connected - your core abstractions)
1. `Repository operational architecture` - 12 edges
2. `Terraform module: iac` - 8 edges
3. `var.lxc_password` - 6 edges
4. `Obsidian Self-hosted LiveSync` - 6 edges
5. `move-anime-seasons.sh script` - 5 edges
6. `Migration plan VM 200 to multi-LXC architecture` - 5 edges
7. `radarr` - 5 edges
8. `sonarr` - 5 edges
9. `LXC 100 — Jellyfin` - 4 edges
10. `LXC 101 — qBittorrent` - 4 edges

## Surprising Connections (you probably didn't know these)
- `Repository operational architecture` --references--> `Migration plan VM 200 to multi-LXC architecture`  [EXTRACTED]
  README.md → MIGRATION.md
- `Jellyfin Compose service` --references--> `Jellyfin GPU passthrough`  [INFERRED]
  docker/100/jellyfin/docker-compose.jellyfin.yml → MIGRATION.md
- `lazylibrarian` --semantically_similar_to--> `shelfarr`  [INFERRED] [semantically similar]
  docker/102/lazylibrarian/docker-compose.lazylibrarian.yml → docker/102/shelfarr/docker-compose.shelfarr.yml
- `proxmox_lxc_guest.jellyfin` --references--> `var.lxc_password`  [EXTRACTED]
  iac/100.tf → iac/variables.tf
- `proxmox_lxc_guest.qbittorrent` --references--> `var.lxc_password`  [EXTRACTED]
  iac/101.tf → iac/variables.tf

## Import Cycles
- None detected.

## Communities (26 total, 12 thin omitted)

### Community 0 - "Cave server architecture"
Cohesion: 0.25
Nodes (8): Cave server architecture, Cloudflare tunnel, lake1t ZFS pool, Multi-LXC migration, Proxmox host, seagate4t ZFS pool, toshiba1t drive, Docker images VM 200

### Community 1 - "update-images.sh"
Cohesion: 0.24
Nodes (9): Home Assistant server panel, Restore or update the dashboard, check_id(), contains_id(), LOCK_FILE, REPO_ROOT, update-images.sh script, usage() (+1 more)

### Community 2 - "Repository operational architecture"
Cohesion: 0.10
Nodes (17): Compose project, LXC 100 — Jellyfin, LXC definition, Operations, Compose project, LXC 101 — qBittorrent, LXC definition, Operations (+9 more)

### Community 3 - "radarr"
Cohesion: 0.52
Nodes (7): lazylibrarian, radarr, swaparr-radarr, shelfarr, sonarr, swaparr-sonarr, filebrowser

### Community 4 - "move-anime-seasons.sh"
Cohesion: 0.29
Nodes (9): die(), record(), rule_end, rule_season, rule_start, season_for_episode(), season_rules, move-anime-seasons.sh script (+1 more)

### Community 5 - "docker/102 Compose project"
Cohesion: 0.40
Nodes (6): Audiobookshelf service, Bazarr service, docker/102 Compose project, FlareSolverr service, Grimmory and MariaDB services, lake1t media libraries

### Community 6 - "docker/101 Compose project"
Cohesion: 0.67
Nodes (4): docker/101 Compose project, ProtonVPN Gluetun service, qBittorrent service, Transmission service

### Community 7 - "immich-server"
Cohesion: 0.67
Nodes (3): database, immich-server, redis

### Community 8 - "provision.py"
Cohesion: 0.22
Nodes (6): base64, Create the dedicated LiveSync database/user; run inside LXC 104., json, pathlib, urllib_error, urllib_request

### Community 20 - "LXC 105 — Immich"
Cohesion: 0.33
Nodes (5): Compose services, LXC 105 — Immich, LXC definition, Operations, Terraform state

### Community 22 - "Migration plan VM 200 to multi-LXC architecture"
Cohesion: 0.29
Nodes (7): docker/100 Compose project, Jellyfin Compose service, Jellyfin GPU passthrough, Migration plan VM 200 to multi-LXC architecture, rsync data backup, Terraform-managed LXCs, ZFS RAIDZ expansion

### Community 23 - "Obsidian Self-hosted LiveSync"
Cohesion: 0.11
Nodes (14): Backups, Check a backup, Android and additional Macs, Connection, Deployment and maintenance, First Mac, Obsidian Self-hosted LiveSync, References (+6 more)

### Community 24 - "Terraform module: iac"
Cohesion: 0.14
Nodes (12): Terraform module: iac, provider.proxmox, proxmox_lxc_guest.arr_stack, proxmox_lxc_guest.immich, proxmox_lxc_guest.jellyfin, proxmox_lxc_guest.monitoring, proxmox_lxc_guest.qbittorrent, var.lxc_password (+4 more)

### Community 28 - "LXC 102 — Arr stack"
Cohesion: 0.33
Nodes (5): Active Compose services, LXC 102 — Arr stack, LXC definition, Operations, RomM first-time setup

## Knowledge Gaps
- **66 isolated node(s):** `var.pm_api_token_id`, `var.pm_api_token_secret`, `backup-critical-data.sh script`, `fix-perms.sh script`, `season_rules` (+61 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 80 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Repository operational architecture` connect `Repository operational architecture` to `update-images.sh`, `LXC 105 — Immich`, `Migration plan VM 200 to multi-LXC architecture`, `Obsidian Self-hosted LiveSync`, `LXC 102 — Arr stack`?**
  _High betweenness centrality (0.151) - this node is a cross-community bridge._
- **Why does `Migration plan VM 200 to multi-LXC architecture` connect `Migration plan VM 200 to multi-LXC architecture` to `Repository operational architecture`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **What connects `var.pm_api_token_id`, `var.pm_api_token_secret`, `backup-critical-data.sh script` to the rest of the system?**
  _66 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Repository operational architecture` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._
- **Should `Obsidian Self-hosted LiveSync` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Should `Terraform module: iac` be split into smaller, more focused modules?**
  _Cohesion score 0.1368421052631579 - nodes in this community are weakly interconnected._