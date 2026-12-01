# Manuel qualité — AVIAMEI Inspection & Expediting

> Système qualité **léger**, aligné sur **NF EN ISO/IEC 17020:2012** (organismes d'inspection).
> Objectif : démontrer aux EPC et aux agences (DNV, Intertek…) une organisation maîtrisée, **sans** engager pour l'instant d'accréditation COFRAC.
> Révision : A — 2026-12 — Rédacteur / approbateur : le dirigeant.

## 1. Identité et périmètre
- **Organisme** : AVIAMEI Inspection & Expediting, fondé en 2019, structure à un inspecteur principal (le dirigeant), avec sous-traitance ponctuelle possible.
- **Type d'organisme** : intention de fonctionner en **type A** (tierce partie indépendante, ISO 17020 annexe A.1) : aucune activité de conception, fabrication, fourniture, installation ou maintenance des équipements inspectés.
- **Activités couvertes** :
  - inspections fournisseur et surveillance de fabrication (*source inspection*) ;
  - témoignage FAT / SAT, épreuves hydrauliques et pneumatiques, essais de performance ;
  - contrôles dimensionnels, visuels et revue documentaire (MDR / dossier fabricant) ;
  - électrique et ATEX ;
  - expediting (suivi d'avancement, relance, colisage, release).
- **Domaines techniques** : machines tournantes (API 676, API 682…), équipements sous pression (ASME VIII, CODAP, DESP 2014/68/UE), électrique et ATEX (IEC/EN 60079, 2014/34/UE), CND et matériaux.
- **Exclusions** : réalisation de CND en propre (sauf qualification individuelle valide), calculs de conception, certification produit.

## 2. Politique qualité (engagements)
1. **Impartialité** : un verdict d'inspection ne dépend que des exigences applicables, jamais de pressions commerciales, de délai ou de relation.
2. **Exactitude** : on rapporte ce qui a été **vu, mesuré ou témoigné**. Ce qui n'a pas été vu est écrit comme tel.
3. **Réactivité** : rapport flash le jour même, rapport complet sous 24 h ouvrées (sauf exigence client).
4. **Confidentialité** : les données client ne quittent pas les canaux convenus (voir P01).
5. **Amélioration continue** : chaque mission alimente le REX (voir P05).

## 3. Correspondance ISO/IEC 17020 → dispositions AVIAMEI

| Clause ISO 17020 | Exigence (résumé) | Disposition AVIAMEI |
|---|---|---|
| 4.1 | Impartialité et indépendance | **P01** + déclaration par mission |
| 4.2 | Confidentialité | **P01** §3 + garde-fous du dépôt |
| 5.1 | Entité juridique, responsabilité civile | Kbis, assurance RC Pro (attestation annuelle, registre R04) |
| 5.2 | Organisation, responsable technique | Le dirigeant = responsable technique et qualité ; suppléance par sous-traitant qualifié si besoin |
| 6.1 | Personnel compétent, qualifié, supervisé | **P04** + matrice R03 |
| 6.2 | Équipements, étalonnage, traçabilité métrologique | **P03** + registre R01 |
| 6.3 | Sous-traitance | **P04** §4 (même exigences de compétence et d'impartialité) |
| 7.1 | Méthodes et procédures d'inspection | **Kit mission** (`kit-mission/`) : check-lists CL-01 à CL-04 |
| 7.2 | Identification des objets inspectés | N° de tag, n° de série et plaque signalétique relevés sur chaque rapport |
| 7.3 | Enregistrements d'inspection | **P02** (dossier mission, photos nommées, données brutes) |
| 7.4 | Rapports et certificats | Modèle `kit-mission/modele-rapport.md` (verdict, références, signature) |
| 7.5 – 7.6 | Réclamations et recours | **P05** §2 |
| 8.2 – 8.4 | Documentation, maîtrise des documents et enregistrements | **P02** |
| 8.5 | Revue de direction | §5 ci-dessous (annuelle) |
| 8.6 | Audits internes | §5 ci-dessous (autoévaluation annuelle sur ce tableau) |
| 8.7 – 8.8 | Actions correctives et préventives | **P05** (registre R02) |

## 4. Documents du système
| Réf. | Document |
|---|---|
| P01 | `P01-impartialite-confidentialite.md` |
| P02 | `P02-documents-enregistrements.md` |
| P03 | `P03-equipements-etalonnage.md` |
| P04 | `P04-competences-qualifications.md` |
| P05 | `P05-non-conformites-reclamations-rex.md` |
| R01 | `registres/R01-equipements.csv` : parc d'équipements et échéances d'étalonnage |
| R02 | `registres/R02-ecarts-rex.csv` : écarts, réclamations, actions, REX |
| R03 | `registres/R03-qualifications.csv` : qualifications et échéances |
| R04 | Registre administratif (Kbis, RC Pro, URSSAF, visites médicales) : **hors dépôt** |

## 5. Pilotage annuel (une demi-journée, en janvier)
**Autoévaluation** : reprendre le tableau §3 ligne par ligne et noter pour chaque clause *conforme / à améliorer / non traité*, avec preuve.

**Revue de direction** (compte rendu d'une page, conservé hors dépôt) :
- missions réalisées, délais de remise des rapports (objectif ≥ 90 % sous 24 h) ;
- réclamations, écarts et efficacité des actions (R02) ;
- échéances d'étalonnage et de qualification de l'année (R01, R03) ;
- risques d'impartialité nouveaux (P01) ;
- décisions : formations, matériel, évolution vers l'accréditation COFRAC (oui / non / quand).

## 6. Vers l'accréditation (si un jour pertinent)
Ce système couvre la structure ISO 17020. Pour une accréditation COFRAC, il faudrait en plus : document d'exigences COFRAC INS REF 02 et guides applicables, portée d'accréditation détaillée, audits internes formels, maîtrise de la supervision des inspecteurs, et évaluation initiale.
**Déclencheur suggéré** : un appel d'offres ou un client qui l'exige contractuellement.
