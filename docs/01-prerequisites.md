# 01 — Prerequisites

This lab is designed to run entirely on a single laptop plus an Azure Database
for PostgreSQL server. You install the tools once and reuse them throughout.

## Tools

| Tool | Why | Install |
| --- | --- | --- |
| Docker Desktop | Runs the Oracle source DB and the app containers | <https://www.docker.com/products/docker-desktop/> |
| Git | Clone this repo / track your work | <https://git-scm.com/downloads> |
| A code editor | Editing SQL and Python | [VS Code](https://code.visualstudio.com/) recommended |
| VS Code PostgreSQL extension *(optional)* | Browse the target DB, run the assisted Oracle→Postgres migration | [Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-ossdata.vscode-pgsql) |

> **Windows note:** Docker Desktop needs the WSL 2 / Virtual Machine Platform
> feature and a reboot the first time. On Apple Silicon and Windows on ARM, all
> images used here (Oracle Free 23ai, `python:3.12-slim`) are multi-arch and
> work natively.

### Install via winget (Windows)

```powershell
winget install -e --id Docker.DockerDesktop
winget install -e --id Git.Git
```

After installing Docker Desktop, **reboot if prompted**, then launch it once and
wait until the engine reports **Running**.

## A target PostgreSQL server

You need an [Azure Database for PostgreSQL — Flexible Server](https://learn.microsoft.com/azure/postgresql/flexible-server/quickstart-create-server-portal)
you can connect to. Have ready:

- **Host** (e.g. `myserver.postgres.database.azure.com`)
- **Port** (`5432`)
- **Database name** (e.g. `postgres`)
- **Admin username**
- **Admin password**
- Your client IP allowed through the server firewall

> Any reachable PostgreSQL works (including a local container), but the labs are
> written against a managed Azure target since that is the real migration goal.

## Verify

```powershell
docker --version
docker info --format '{{.OSType}} / {{.ServerVersion}}'   # expect: linux / <version>
git --version
```

If `docker info` reports a running Linux engine, you are ready.

## Get the lab files

```powershell
git clone https://github.com/Balunywa/oracle-to-postgres-the-hard-way.git
cd oracle-to-postgres-the-hard-way
```

Next: [02 — Provision the Oracle Source Database](02-oracle-source.md)
