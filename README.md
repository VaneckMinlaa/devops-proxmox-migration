# Migration Proxmox (Ansible + Python)

Pipeline lab : prechecks → migration offline → postchecks → rapport → rollback optionnel.

## Prérequis

- Nœud de contrôle avec Ansible (recommandé : `pve1`)
- Cluster Proxmox joignable en SSH
- Variables d’environnement pour les secrets (voir ci-dessous)

## Secrets (variables d’environnement)

Les mots de passe **ne sont pas** dans Git. Copier l’exemple puis exporter :

```bash
cp .env.example .env
# éditer .env
set -a && source .env && set +a
```

| Variable | Rôle |
|----------|------|
| `PROXMOX_SSH_USER` | Utilisateur SSH (défaut `root`) |
| `PROXMOX_SSH_PASSWORD` | Mot de passe SSH des nœuds Proxmox |

Chargement Ansible : `group_vars/proxmox.yml` via `lookup('env', ...)`.

## Lancer le pipeline

Depuis la racine du projet (sur le contrôleur Ansible) :

```bash
ansible-playbook PlayBooks/Site.yml
# ou étape par étape :
ansible-playbook PlayBooks/Precheck.yml
ansible-playbook PlayBooks/Migration.yml
ansible-playbook PlayBooks/Postcheck.yml -e strict_ping=false
ansible-playbook PlayBooks/Log.yml
```

Variables métier (non secrètes) : `Groupe Variables/all.yml`  
Inventaire : `inventorys.ini`
