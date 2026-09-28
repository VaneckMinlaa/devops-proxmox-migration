#Requires -Version 5.1
<#
.SYNOPSIS
  Active Ansible CLI sur Windows (version only) + rappels lab.

NOTE:
  ansible-core 2.21 n'est PAS un control node officiel sous Windows.
  Pour executer les playbooks du projet, installe Ansible sur pve1 (Debian):

    python3 scripts/install_ansible_on_pve.py --password "TON_MOT_DE_PASSE"

  Puis (depuis une console / scp) copie le repo vers /root/datacenter-migration
#>
$Scripts = Join-Path $env:LOCALAPPDATA "Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\Scripts"
$Stubs = Join-Path $PSScriptRoot "win_stubs"

$env:Path = "$Scripts;" + $env:Path
$env:PYTHONPATH = "$Stubs;" + $env:PYTHONPATH
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
$env:ANSIBLE_CONFIG = (Join-Path (Split-Path $PSScriptRoot -Parent) "ansible.cfg")

Write-Host "=== Ansible CLI (Windows lab patch) ===" -ForegroundColor Cyan
ansible --version
Write-Host ""
Write-Host "Pour lancer les playbooks: utilise pve1 comme control node." -ForegroundColor Yellow
Write-Host "1) Demarre pve1/pve2 dans VMware"
Write-Host "2) python3 scripts/install_ansible_on_pve.py --password `"...`""
Write-Host "3) scp -r projet root@192.168.112.128:/root/datacenter-migration"
