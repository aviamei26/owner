# CL-00 — Préparation et clôture de mission
*Rév. A 2026-12*

## A. Revue documentaire (J-3)
- [ ] Ordre de mission / NOI reçu : client, fabricant, adresse, date, heure, contact sur site, points ITP à témoigner (H / W / R)
- [ ] **Indépendance** : aucun conflit d'intérêt avec le fabricant (P01). Déclaration signée si demandée
- [ ] **Compétence** : chaque domaine de l'ITP est couvert par une qualification ou une expérience (P04)
- [ ] ITP : révision en vigueur et approuvée par le client
- [ ] Spécifications et datasheets : révision citée dans le bon de commande
- [ ] Code et édition applicables identifiés (ex. API 682 4th ed., ASME VIII Div.1 édition xxxx)
- [ ] Procédures d'essai du fabricant **approuvées** (hydro, performance, running test, FAT électrique…)
- [ ] Plans approuvés (GA, P&ID, schéma électrique) : statut « approved / code 1 »
- [ ] Résultats et NC des visites précédentes : points ouverts à vérifier
- [ ] Questions ouvertes listées pour le fabricant

## B. Mail de préparation au fabricant (J-3) — modèle
> Objet : [Projet] — [Tag] — Inspection du [date] — préparation
>
> Bonjour, en vue de l'inspection du [date] à [heure], merci de confirmer :
> 1. la disponibilité de l'équipement **prêt pour l'essai** (pas en cours de montage) ;
> 2. les **certificats d'étalonnage** valides des instruments d'essai (manomètres, enregistreurs, débitmètres, multimètres) ;
> 3. les procédures d'essai approuvées et les révisions des plans ;
> 4. les certificats matière (EN 10204 3.1/3.2) et rapports CND déjà disponibles ;
> 5. le nom du responsable qualité présent.
>
> Merci de prévoir les EPI visiteurs, ou d'indiquer les exigences du site.

*English:*
> Subject: [Project] — [Tag] — Inspection on [date] — preparation
>
> Dear [Name], ahead of the inspection on [date] at [time], please confirm: (1) equipment **ready for test**; (2) **valid calibration certificates** of all test instruments; (3) approved test procedures and drawing revisions; (4) material certificates (EN 10204 3.1/3.2) and available NDE reports; (5) QC representative attending. Best regards.

## C. Veille de mission (J-1)
- [ ] Confirmation écrite du fabricant reçue (sinon : appeler, puis prévenir le donneur d'ordre)
- [ ] Planning de vol vérifié : **aucun conflit**, marge de repos suffisante
- [ ] Transport, hébergement, accès site (badge, induction sécurité, pièce d'identité)
- [ ] EPI : chaussures de sécurité, casque, lunettes, bouchons d'oreille, gilet, gants. Vêtements antistatiques si zone ATEX
- [ ] Instruments AVIAMEI vérifiés et étalonnage valide (R01)
- [ ] Tablette et téléphone chargés, batterie externe, check-list métier (CL-01 à CL-04) prête
- [ ] Dossier mission créé (`creer-dossier-mission.sh`)

## D. Clôture (J-0 soir → J+1)
- [ ] Photos renommées (`Tag_PointITP_nn_description`)
- [ ] Rapport flash envoyé le jour même : verdict + NC majeures
- [ ] Rapport complet sous 24 h ouvrées (modèle `modele-rapport.md`)
- [ ] IRN / release note émise **seulement** si tous les points H/W requis sont OK ou acceptés par le client
- [ ] PV signés scannés dans `03_Terrain`
- [ ] Facture envoyée **avec** le rapport (feuille de temps et frais)
- [ ] REX en 3 lignes dans `qualite/registres/R02-ecarts-rex.csv`
- [ ] Prochaine visite ou point ouvert noté dans l'agenda
