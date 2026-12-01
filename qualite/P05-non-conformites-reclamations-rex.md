# P05 — Écarts internes, réclamations, recours et REX
*ISO/IEC 17020 §7.5, §7.6, §8.7, §8.8 — Rév. A 2026-12*

> Esprit : celui du REX aviation. On remonte les écarts **sans chercher de coupable**, et on corrige le système, pas seulement le symptôme.

## 1. Ce qu'on enregistre dans `registres/R02-ecarts-rex.csv`
| Type | Exemples |
|---|---|
| **Écart interne** | Rapport remis en retard, erreur dans un rapport, instrument non vérifié, photo manquante |
| **Réclamation** | Insatisfaction exprimée par un client, une agence ou un fabricant |
| **Recours** | Contestation formelle d'un verdict d'inspection |
| **REX** | Bonne pratique ou piège rencontré en mission, même sans écart |

## 2. Traitement d'une réclamation ou d'un recours
1. **Accusé de réception** sous 48 h ouvrées.
2. **Analyse factuelle** : relire le dossier mission (photos, relevés, PV). Le verdict est réexaminé contre l'exigence, pas contre l'insistance.
3. **Réponse écrite** motivée au plaignant.
4. **Recours sur un verdict** : idéalement réexaminé par une personne qualifiée qui n'a pas réalisé l'inspection (sous-traitant ou pair). Si ce n'est pas possible, le signaler au client.
5. Clôture enregistrée dans R02.

## 3. Action corrective (méthode courte)
Pour chaque écart significatif :
1. **Correction immédiate** : réparer le livrable (rapport en Rév. 1, information du client).
2. **Cause racine** : 5 pourquoi, en 5 lignes maximum.
3. **Action sur le système** : modifier une check-list, un modèle ou une procédure (nouvelle révision dans Git).
4. **Vérification d'efficacité** à la revue annuelle : l'écart s'est-il reproduit ?

## 4. REX de fin de mission (2 minutes)
Trois questions, une ligne chacune dans R02 :
- Qu'est-ce qui a bien marché ?
- Qu'est-ce qui m'a fait perdre du temps ?
- Quel point ajouter à la check-list ?

Un point qui revient **2 fois** entre dans la check-list concernée.
