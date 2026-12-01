# P02 — Maîtrise des documents et des enregistrements (traçabilité)
*ISO/IEC 17020 §7.3, §8.2–8.4 — Rév. A 2026-12*

## 1. Documents internes (ce dépôt)
- Les procédures, check-lists et modèles vivent dans ce dépôt Git : **l'historique Git est la maîtrise des versions** (qui, quoi, quand).
- Chaque document porte en tête sa révision (`Rév. A`, `B`…) et sa date `AAAA-MM`.
- Une modification significative = nouvelle révision + une ligne dans `memoire/journal.md`.

## 2. Documents externes (référentiels)
- Tenir à jour la liste des éditions de normes utilisées (API 676, API 682, ASME VIII, CODAP, IEC 60079…) : **l'édition applicable est celle imposée par le contrat ou le bon de commande**, pas forcément la dernière.
- Sur chaque rapport : citer la norme **avec son édition** (ex. « API 682, 4th ed. »).

## 3. Enregistrements de mission (hors dépôt)
Un dossier par mission, créé par `kit-mission/creer-dossier-mission.sh` :

```
AAAA-MM-JJ_Client_Fabricant_Equipement/
  00_Admin        ordre de mission, NOI, déclaration d'indépendance, frais
  01_Docs-client  spécifications, plans, ITP, datasheets (révisions reçues)
  02_Preparation  check-list remplie avant visite, questions au fabricant
  03_Terrain      photos, notes, relevés bruts, copies de PV signés
  04_Rapports     rapport flash, rapport complet, IRN (PDF signés)
  05_Facture      facture et justificatifs
```

### Règles de nommage
- Photos : `Tag_PointITP_nn_description.jpg` (ex. `P-101A_H04_03_hydro-manometre.jpg`), renommées **le soir même**.
- Rapports : `AAAAMMJJ_Tag_TypeVisite_RevX.pdf` (ex. `20261201_P-101A_FAT_Rev0.pdf`).

### Ce qu'un enregistrement doit permettre de reconstituer
Pour chaque point d'inspection : **quoi** (tag, n° de série), **contre quoi** (exigence et révision), **comment** (méthode, instrument et son n° de série d'étalonnage), **résultat** (valeur mesurée, critère, verdict), **qui** et **quand**.

## 4. Conservation et sauvegarde
- Dossiers missions : stockage synchronisé avec sauvegarde (règle 3-2-1 : 3 copies, 2 supports, 1 hors site).
- Durée : selon contrat, à défaut 10 ans (P01 §3).
- Archivage d'un dossier clos : passage en lecture seule, export PDF des rapports signés.
