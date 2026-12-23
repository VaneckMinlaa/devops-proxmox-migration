# Migration Proxmox (Ansible + Python)

Automatisation, sur un lab Proxmox VE à deux nœuds, de la migration hors ligne d'une machine virtuelle : contrôles avant, migration, contrôles après, retour sur le nœud source si les contrôles échouent, puis rapport. Les secrets restent hors de Git.

## Déroulé

```mermaid
flowchart LR
    pre[Precheck<br/>VM, verrou, ISO,<br/>espace, nœud cible] --> mig[Migration<br/>arrêt, qm migrate,<br/>démarrage sur la cible]
    mig --> post{Postcheck<br/>VM running sur la cible,<br/>ping applicatif}
    post -->|OK| rap[Rapport]
    post -->|KO| rb[Rollback<br/>retour et redémarrage<br/>sur la source] --> rap
```

| Étape | Playbook | Contrôles et actions |
| --- | --- | --- |
| Avant | `PlayBooks/Precheck.yml` | La VM existe et n'est pas verrouillée, aucun ISO n'est monté, le stockage cible a au moins `min_free_space_gb` Go libres, le nœud cible répond |
| Migration | `PlayBooks/Migration.yml` | Arrêt propre (forcé si besoin), migration hors ligne vers `target_node`, vérification sur la cible, démarrage |
| Après | `PlayBooks/Postcheck.yml` | La VM tourne sur la cible, l'IP applicative répond au ping (bloquant sauf avec `strict_ping=false`) |
| Rapport | `PlayBooks/Log.yml` | Rapport généré par `Script/log.py` |
| Tout | `PlayBooks/Site.yml` | Enchaîne les étapes et déclenche le retour arrière si les contrôles après migration échouent |

## Prérequis

- Nœud de contrôle avec Ansible (recommandé : `pve1`)
- Cluster Proxmox joignable en SSH
- Variables d'environnement pour les secrets (voir ci-dessous)

Ansible n'est pas officiellement supporté comme nœud de contrôle sous Windows. `scripts/use-ansible.ps1` et les modules factices de `scripts/win_stubs/` permettent d'utiliser la ligne de commande, mais les playbooks se lancent depuis `pve1` : voir [docs/INSTALL-ANSIBLE.md](docs/INSTALL-ANSIBLE.md) et `scripts/install_ansible_on_pve.py`.

## Secrets (variables d'environnement)

Les mots de passe **ne sont pas** dans Git. Copier l'exemple puis exporter :

```bash
cp .env.example .env
# éditer .env
set -a && source .env && set +a
```

| Variable | Rôle |
| --- | --- |
| `PROXMOX_SSH_USER` | Utilisateur SSH (défaut `root`) |
| `PROXMOX_SSH_PASSWORD` | Mot de passe SSH des nœuds Proxmox |

Chargement Ansible : `group_vars/proxmox.yml` via `lookup('env', ...)`.

## Configuration

Variables métier, non secrètes, dans `Groupe Variables/all.yml` :

| Variable | Exemple | Rôle |
| --- | --- | --- |
| `vm_id`, `vm_name` | `100`, `app01` | VM à migrer |
| `source_node`, `target_node` | `pve1`, `pve2` | Nœuds de départ et d'arrivée |
| `app_ip` | – | IP testée après migration |
| `min_free_space_gb` | `10` | Espace libre minimal sur la cible |

Inventaire : `inventorys.ini` (groupe `proxmox`).

## Lancer le pipeline

Depuis la racine du projet, sur le contrôleur Ansible :

```bash
ansible-playbook PlayBooks/Site.yml
# ou étape par étape :
ansible-playbook PlayBooks/Precheck.yml
ansible-playbook PlayBooks/Migration.yml
ansible-playbook PlayBooks/Postcheck.yml -e strict_ping=false
ansible-playbook PlayBooks/Log.yml
```

## Organisation du dépôt

```text
PlayBooks/          Precheck, Migration, Postcheck, Log, Site
Groupe Variables/   Variables métier (VM, nœuds, seuils)
group_vars/         Connexion SSH, lue dans l'environnement
inventorys.ini      Nœuds Proxmox
Script/log.py       Génération du rapport
scripts/            Installation d'Ansible sur pve1, outillage Windows
docs/               Installation d'Ansible
```

## Auteur

Vaneck Minla'a Dongmo Mintidem, étudiant ingénieur à l'Université de Technologie de Troyes, orienté DevOps et Cloud.
