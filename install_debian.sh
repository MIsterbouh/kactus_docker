#!/bin/bash

# Kactus Docker Project - Debian Installation Script (Portainer Bootstrap)

set -e

echo "Starting Kactus Project Installation (Portainer Mode)..."

# 1. Update System
echo "[+] Updating system packages..."
sudo apt-get update && sudo apt-get upgrade -y

# 2. Install Docker & Docker Compose if not present
if ! command -v docker &> /dev/null; then
    echo "[+] Docker not found. Installing..."
    
    sudo apt-get install -y ca-certificates curl gnupg
    sudo install -m 0755 -d /etc/apt/keyrings
    curl -fsSL https://download.docker.com/linux/debian/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
    sudo chmod a+r /etc/apt/keyrings/docker.gpg

    echo \
      "deb [arch="$(dpkg --print-architecture)" signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/debian \
      "$(. /etc/os-release && echo "$VERSION_CODENAME")" stable" | \
      sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

    sudo apt-get update
    sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    
    sudo systemctl enable docker
    sudo systemctl start docker
    sudo usermod -aG docker $USER
else
    echo "[+] Docker is already installed."
fi

# 3. Create Networks
echo "[+] Creating external networks..."
docker network create frontend || true
docker network create backend || true
docker network create monitoring || true

# 4. Deploy Portainer
echo "[+] Deploying Portainer..."
docker run -d -p 8000:8000 -p 9000:9000 --name=portainer --restart=always -v /var/run/docker.sock:/var/run/docker.sock -v portainer_data:/data portainer/portainer-ce:latest

echo "---------------------------------------------------"
echo "Installation Complete!"
echo "1. Access Portainer at http://localhost:9000"
echo "2. Create admin user."
echo "3. Go to Stacks > Add stack."
echo "4. Copy/Paste content from 'stacks/' folder for each service."
echo "---------------------------------------------------"
