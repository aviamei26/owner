# P03 — Équipements de mesure et étalonnage
*ISO/IEC 17020 §6.2 — Rév. A 2026-12*

## 1. Principe
Un instrument AVIAMEI utilisé pour **mesurer** (et non simplement pour observer) est :
1. identifié de façon unique (`AV-xx`) ;
2. inscrit au registre `registres/R01-equipements.csv` ;
3. étalonné avec **traçabilité métrologique** (laboratoire COFRAC ou équivalent signataire ILAC) ;
4. vérifié avant chaque mission.

## 2. Périodicités indicatives
À ajuster selon l'usage, les recommandations du fabricant et l'historique des dérives constatées.

| Instrument | Périodicité | Vérification intermédiaire |
|---|---|---|
| Pied à coulisse, micromètre | 12 mois | Cale étalon avant mission |
| Mètre ruban | 24 mois | Comparaison avec un réglet étalonné |
| Mesureur d'épaisseur de revêtement (DFT) | 12 mois | Cales de référence sur site (à chaque usage) |
| Thermomètre / thermocouple de contact | 12 mois | Comparaison croisée |
| Jauges de soudure, rugosimètre | 12 à 24 mois | Échantillon de référence |
| Lampe UV (CND ressuage / magnétoscopie), si utilisée | 12 mois | Mesure d'intensité selon ISO 3059 |

## 3. Instruments du fabricant (cas le plus fréquent en FAT)
L'inspecteur ne valide pas une mesure faite avec un instrument dont la validité n'est pas démontrée. À chaque essai témoigné :
- relever le n° de série du manomètre, enregistreur, débitmètre… ;
- vérifier le certificat d'étalonnage : **date de validité**, **traçabilité**, et **plage adaptée** (ASME VIII Div.1 UG-102 : plage du manomètre de préférence ≈ 2 × la pression d'épreuve, jamais < 1,5 × ni > 4 ×) ;
- noter ces références dans le rapport ;
- certificat absent ou expiré = **réserve** au rapport, ou essai non témoigné selon gravité.

## 4. Instrument trouvé hors tolérance
1. Retrait immédiat (étiquette « hors service »).
2. Revue des missions réalisées depuis le dernier étalonnage conforme : la mesure erronée a-t-elle pu changer un verdict ?
3. Si oui : information du donneur d'ordre et ligne dans le registre R02.
