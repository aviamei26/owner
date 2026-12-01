# Kit mission AVIAMEI

> Une mission = une procédure, comme un vol : **préparation → exécution → débriefing**.
> Les check-lists sont des **aide-mémoire**. L'ITP, la spécification et le code imposés par le contrat priment toujours.

## Contenu
| Fichier | Usage |
|---|---|
| `CL-00-preparation-cloture.md` | Avant chaque mission (J-3 → J-0) et après (clôture, facture, REX) |
| `CL-01-machines-tournantes.md` | Pompes volumétriques API 676, garnitures API 682, essais mécaniques |
| `CL-02-pression-epreuve.md` | Équipements sous pression ASME VIII / CODAP / DESP : épreuve hydraulique |
| `CL-03-electrique-atex.md` | Matériel électrique, moteurs, panneaux, ATEX / IECEx |
| `CL-04-dimensionnel-visuel-colisage.md` | Dimensionnel, visuel, peinture, marquage, colisage / release |
| `modele-rapport.md` | Structure du rapport AVIAMEI (page verdict en tête) |
| `creer-dossier-mission.sh` | Crée l'arborescence standard d'un dossier mission |

## Déroulé type

```
J-3  CL-00 §A  Revue ITP + documents, mail de préparation au fabricant
J-1  CL-00 §B  Logistique, EPI, instruments vérifiés, check-list métier imprimée
J-0  CL-0x     Exécution sur site, photos nommées, PV signés
J-0  soir      Rapport flash (skill `rapport-inspection`)
J+1            Rapport complet + IRN si applicable
J+1  CL-00 §D  Facture avec le rapport, REX en 3 lignes (registre R02)
```

## Créer un dossier mission
```bash
./kit-mission/creer-dossier-mission.sh 2026-12-15 ClientX FabricantA P-101A ~/Missions
```
Le dossier est créé **hors du dépôt** (données client = jamais dans Git, voir `qualite/P01`).

## Codes de verdict (communs à toutes les check-lists et au rapport)
| Code | Signification |
|---|---|
| **OK** | Conforme à l'exigence |
| **NC** | Non conforme : écart chiffré, exigence citée, photo |
| **OBS** | Observation : conforme mais point d'attention |
| **NV** | Non vu / non témoigné : ne jamais cocher OK par défaut |
| **SO** | Sans objet |

## Les 3 règles d'or
1. **Ce qui n'est pas vu est NV**, jamais OK.
2. **Chaque mesure** = valeur + critère + instrument (n° de série et validité d'étalonnage).
3. **Chaque NC** = exigence (document, révision, clause) + écart chiffré + photo.
