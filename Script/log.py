#!/usr/bin/env python3
from datetime import datetime, timezone
import json
import os
import sys

def main():
    status = sys.argv[1] if len(sys.argv) > 1 else "UNKNOWN"
    vm_id = sys.argv[2] if len(sys.argv) > 2 else "?"
    source = sys.argv[3] if len(sys.argv) > 3 else "?"
    target = sys.argv[4] if len(sys.argv) > 4 else "?"
    detail = sys.argv[5] if len(sys.argv) > 5 else ""

    os.makedirs("reports", exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    path = f"reports/migration-{stamp}.md"

    content = f"""# Rapport migration

- Horodatage UTC : {stamp}
- VM : {vm_id}
- Trajet : {source} -> {target}
- Statut : **{status}**
- Detail : {detail}

## Checklist DevOps
- [x] Prechecks
- [x] Migration
- [x] Postchecks (Proxmox)
- [ ] Ping applicatif (selon lab)
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    meta = {"file": path, "status": status, "vm_id": vm_id}
    print(json.dumps(meta))
    print(f"Rapport ecrit: {path}")

if __name__ == "__main__":
    main()