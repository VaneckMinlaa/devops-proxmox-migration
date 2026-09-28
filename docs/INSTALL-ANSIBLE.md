# Installer / utiliser Ansible (lab Data Center)

## Statut

- `ansible-core 2.21.4` est installé sur Windows.
- `ansible --version` fonctionne (avec patches lab + stubs).
- **Exécuter des playbooks depuis Windows n’est pas fiable** (Ansible n’est pas un control node officiel sous Windows).
- **Solution projet :** installer Ansible sur **pve1** (Debian/Proxmox) et lancer les playbooks depuis là.

## Démarrage rapide

### 1. Sur Windows — vérifier la CLI

Dans PowerShell :

```powershell
cd "D:\Projects\Projet GitHub\DevOps\Data Center"
. .\scripts\use-ansible.ps1
```

### 2. Allumer pve1 / pve2 dans VMware

Vérifie :

```powershell
ping 192.168.112.128
ping 192.168.112.129
```

### 3. Installer Ansible sur pve1

```powershell
python3 scripts\install_ansible_on_pve.py --password "TON_MOT_DE_PASSE_ROOT"
```

### 4. Copier le projet sur pve1

```powershell
scp -r "D:\Projects\Projet GitHub\DevOps\Data Center\*" root@192.168.112.128:/root/datacenter-migration/
```

(Accepte l’empreinte SSH si demandé.)

### 5. Lancer depuis pve1

```bash
ssh root@192.168.112.128
cd /root/datacenter-migration
ansible proxmox -i inventorys.ini -m ping
```

## Fichiers utiles

| Fichier | Rôle |
|---|---|
| `scripts/use-ansible.ps1` | Active PATH + stubs Windows |
| `scripts/install_ansible_on_pve.py` | Installe ansible-core sur pve1 |
| `scripts/win_stubs/` | Stubs Unix pour CLI Windows |
| `inventorys.ini` | Inventaire corrigé (`[proxmox:vars]`) |
| `ansible.cfg` | forks=1, host_key_checking=False |

## Sécurité

Ne committe pas de mots de passe en clair sur un dépôt public.
