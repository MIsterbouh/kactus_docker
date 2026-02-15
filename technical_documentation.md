# Documentation Technique - Projet Kactus Docker (Architecture Stacks)

## 1. Vue d'ensemble de l'Architecture
Ce projet met en œuvre une architecture conteneurisée basée sur **Docker** et orchestrée par **Portainer**.
Contrairement à une architecture monolithique, chaque service est déployé comme une **Stack Portainer** indépendante, facilitant la maintenance et les mises à jour granulaires.

### Réseaux
Trois réseaux externes sont créés lors de l'installation pour connecter les stacks entre elles :
- **`frontend`** : Réseau public pour les applications web (WordPress, phpIPAM, App Interne).
- **`backend`** : Réseau privé pour les bases de données (MariaDB).
- **`monitoring`** : Réseau dédié à la supervision (Prometheus, Grafana, Loki).

## 2. Services et Stacks
Les fichiers de déploiement se trouvent dans le dossier `stacks/`.

### 2.1 Stack WordPress (`stacks/wordpress/docker-compose.yml`)
- **Services** : `wordpress`, `db` (MariaDB).
- **Réseaux** : Connecté à `frontend` et `backend`.
- **Volumes** : `wp_data`, `db_data`.

### 2.2 Stack phpIPAM (`stacks/phpipam/docker-compose.yml`)
- **Services** : `phpipam-web`.
- **Dépendance** : Utilise la base de données de la stack WordPress (ou une dédiée si configuré).
- **Réseaux** : Connecté à `frontend` et `backend`.

### 2.3 Stack Monitoring (`stacks/monitoring/docker-compose.yml`)
- **Services** :
  - `prometheus` : Collecte des métriques.
  - `grafana` : Tableaux de bord.
  - `loki` : Agrégation des logs.
  - `promtail` : Envoi des logs Docker vers Loki.
  - `cadvisor` : Métriques conteneurs.
  - `node-exporter` : Métriques hôte.
- **Réseaux** : `monitoring`.

### 2.4 Stack App Interne (`stacks/internal_app/docker-compose.yml`)
- **Services** : `internal_app` (Node.js simulé).
- **Réseaux** : `frontend`.

### 2.5 Stack Portainer
- Déployé initialement par le script d'installation (`install_debian.sh`) pour gérer tout le reste.

## 3. Configuration

### 3.1 Variables d'Environnement
Chaque stack peut utiliser les variables définies dans le fichier `.env` global.
Dans Portainer, vous pouvez soit copier le contenu du `.env`, soit charger le fichier directement lors de la création de la stack.

### 3.2 Persistance
Les volumes sont nommés (ex: `wp_data`) et gérés par Docker.
Les scripts de sauvegarde (`maintenance/`) sont compatibles avec cette architecture.

## 4. Sécurité
- **Isolation** : Les bases de données ne sont pas exposées sur le réseau `frontend`.
- **Scan** : Le script `security/trivy.sh` peut scanner les images utilisées par les stacks.

## 5. Maintenance
- **Sauvegarde** : Utiliser `maintenance/backup_all.sh` (arrête temporairement les conteneurs pour snapshot).
- **Restauration** : Utiliser `maintenance/restore_all.sh`.
- **Mise à jour** : Via Portainer, cliquer sur "Update the stack" pour tirer les dernières images.

## 6. Guide de Démarrage Rapide

1.  Lancer `./install_debian.sh` sur le serveur.
2.  Accéder à Portainer (`http://IP:9000`).
3.  Créer les stacks en uploadant les fichiers YAML du dossier `stacks/`.
