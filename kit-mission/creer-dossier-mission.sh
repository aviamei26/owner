#!/usr/bin/env bash
# Crée l'arborescence standard d'un dossier mission AVIAMEI (voir qualite/P02).
# Usage : creer-dossier-mission.sh AAAA-MM-JJ Client Fabricant Equipement [dossier_racine]
# Le dossier racine par défaut est ~/Missions : HORS du dépôt Git (données client).
set -euo pipefail
if [ $# -lt 4 ]; then
  echo "Usage : $0 AAAA-MM-JJ Client Fabricant Equipement [dossier_racine]" >&2; exit 1
fi
date="$1"; client="$2"; fab="$3"; equip="$4"; racine="${5:-$HOME/Missions}"
[[ "$date" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || { echo "Date attendue au format AAAA-MM-JJ" >&2; exit 1; }
depot=$(git -C "$(dirname "$0")" rev-parse --show-toplevel 2>/dev/null || true)
racine_abs=$(realpath -m "$racine")
if [ -n "$depot" ] && [[ "$racine_abs/" == "$depot/"* ]]; then
  echo "Refusé : le dossier mission ne doit pas être dans le dépôt Git ($depot)." >&2; exit 1
fi
mkdir -p "$racine_abs"
nom=$(printf '%s_%s_%s_%s' "$date" "$client" "$fab" "$equip" | tr ' /' '--')
cible="$racine_abs/$nom"
[ -e "$cible" ] && { echo "Existe déjà : $cible" >&2; exit 1; }
for d in 00_Admin 01_Docs-client 02_Preparation 03_Terrain/photos 04_Rapports 05_Facture; do
  mkdir -p "$cible/$d"
done
kit=$(cd "$(dirname "$0")" && pwd)
cp "$kit/CL-00-preparation-cloture.md" "$cible/02_Preparation/"
cat > "$cible/LISEZMOI.txt" <<TXT
Mission : $nom
Créée le : $(date +%F)
Check-list métier à copier dans 02_Preparation : CL-01 / CL-02 / CL-03 / CL-04 (dans $kit)
Nommage des photos : Tag_PointITP_nn_description.jpg
Nommage des rapports : AAAAMMJJ_Tag_TypeVisite_RevX.pdf
TXT
echo "Dossier créé : $cible"
