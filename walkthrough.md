# Kactus Docker Migration - Walkthrough

## Overview
This project implements a containerized infrastructure for Kactus services using Docker and Docker Compose. It includes:
- **Business Services**: WordPress, phpIPAM.
- **Internal App**: A simulated Node.js application.
- **Management**: Portainer.
- **Monitoring**: Prometheus, Grafana, Loki, Promtail, cAdvisor, Node Exporter.
- **Security**: Trivy scanning script.

## Prerequisites
- **Debian 11/12** (or compatible Linux distribution).
- **Git** installed (`sudo apt install git`).

## Setup & Deployment (Debian)

1. **Clone/Copy the project to your Debian server**:
   ```bash
   # Example if using git
   git clone <your-repo-url> kactus_docker
   cd kactus_docker
   ```

2. **Make the installation script executable and run it**:
   This script will install Docker, Docker Compose, set permissions, and start the services.
   ```bash
  ./install_debian.sh
   ```

## 1. Option A: Using Git (Recommended)

**Prerequisite**: You must install [Git for Windows](https://git-scm.com/download/win) on your computer.

### Step 1: Initialize the Repository on Windows
Since Git was not found in your terminal, you need to install it first. Once installed, run these commands in your project folder:

```powershell
# 1. Initialize Git
git init

# 2. Add all files
git add .

# 3. Commit changes
git commit -m "Initial version"
```

### Step 2: Push to a Remote Server (GitHub/GitLab)
1.  **Create a new repository** on your Git provider (GitHub, GitLab, Bitbucket).
2.  **Copy the Repository URL**:
    - **GitHub**: Click the green **Code** button and copy the URL under "HTTPS" (looks like `https://github.com/username/repo.git`).
    - **GitLab**: Click the blue **Code** button and copy the URL under "Clone with HTTPS".
3.  Link your local folder to the remote repository:
    ```powershell
    git remote add origin <your-repo-url>
    git branch -M main
    git push -u origin main
    ```

### Step 3: Clone on Debian
Connect to your Debian server and run:
```bash
git clone <your-repo-url> kactus_docker
cd kactus_docker
```

---

## 2. Option B: Manual Transfer (No Git required)

If you don't want to use Git, I have created a compressed archive **`kactus_docker.tar`** containing all the necessary files.

1.  **Copy the file to Debian** (using SCP or WinSCP):
    ```powershell
    # Example using SCP from Windows
    scp kactus_docker.tar user@your-debian-ip:/home/user/
    ```

2.  **Extract on Debian**:
    ```bash
    # Connect to your Debian server
    mkdir kactus_docker
    mv kactus_docker.tar kactus_docker/
    cd kactus_docker
    tar -xvf kactus_docker.tar
    ```

3.  **Run Installation**:
    ```bash
    chmod +x install_debian.sh
    ./install_debian.sh
    ```

    ./install_debian.sh
    ```

## Maintenance & Reinstallation

If you need to **reinstall or restart a specific monitoring tool** without affecting the rest of the stack, use the scripts in the `maintenance/` folder:

```bash
cd maintenance
chmod +x *.sh

# Examples:
./reinstall_grafana.sh     # Reinstalls Grafana
./reinstall_prometheus.sh  # Reinstalls Prometheus
./reinstall_loki.sh        # Reinstalls Loki
./reinstall_promtail.sh    # Reinstalls Promtail
```

./reinstall_promtail.sh    # Reinstalls Promtail
```

## Backup & Restore

The project includes a comprehensive backup system in the `maintenance` folder.

### Global Backup (All System)
To backup the entire stack (services are stopped briefly):
```bash
./maintenance/backup_all.sh
```
Files will be saved in `maintenance/backups_data/`.

### Individual Service Backup
To backup specific components:
```bash
./maintenance/backup_wordpress.sh   # Backs up WordPress + DB
./maintenance/backup_phpipam.sh     # Backs up phpIPAM + DB
./maintenance/backup_monitoring.sh  # Backs up Prometheus/Grafana/Loki data
```

### Restore
To restore data (WARNING: Overwrites current data):
```bash
# Restore everything
./maintenance/restore_all.sh <timestamp>

# Restore specific service
./maintenance/restore_wordpress.sh <timestamp>
./maintenance/restore_phpipam.sh <timestamp>
./maintenance/restore_monitoring.sh <timestamp>
```

## Security Scanning

Run the Trivy scanning script to audit the Docker images:

```bash
chmod +x security/trivy.sh
./security/trivy.sh
```

## Accessing Services

| Service | URL | Default Credentials (Change on first login!) |
|---------|-----|-------------------|
| **WordPress** | [http://<your-server-ip>:8080](http://<your-server-ip>:8080) | Setup on first visit |
| **phpIPAM** | [http://<your-server-ip>:8081](http://<your-server-ip>:8081) | Admin / ipamadmin (check docs) |
| **Internal App** | [http://<your-server-ip>:8082](http://<your-server-ip>:8082) | N/A |
| **Portainer** | [http://<your-server-ip>:9000](http://<your-server-ip>:9000) | Setup admin user on first visit |
| **Grafana** | [http://<your-server-ip>:3000](http://<your-server-ip>:3000) | admin / admin |
| **Prometheus** | [http://<your-server-ip>:9090](http://<your-server-ip>:9090) | N/A |

## Project Structure

```
kactus_docker/
├── docker-compose.yml          # Main orchestration file
├── .env                        # Environment variables (passwords, ports)
├── management/
│   └── portainer/              # Portainer data
├── monitoring/
│   ├── prometheus/             # Prometheus config
│   ├── grafana/                # Grafana datasources
│   ├── loki/                   # Loki config
│   └── promtail/               # Promtail config
├── services/
│   ├── wordpress/              # WordPress data
│   ├── phpipam/                # phpIPAM data
│   └── internal_app/           # Simulated internal app code
└── security/
    └── trivy.ps1               # Security scan script
```
