# CLAUDE.md — Mémoire de travail

> Fichier chargé automatiquement à chaque session. **Rester sous ~80 lignes.**
> Le détail vit dans `memoire/` et n'est lu qu'au besoin (économie de contexte).

## Profil
- Pilote de ligne B737 (court/moyen-courrier) + instructeur aéroclub.
- Ingénieur mécatronique (ENS Cachan, Énergies), fondateur d'AVIAMEI Inspection & Expediting (2019) : TPI, FAT/SAT, surveillance de fabrication, expediting — Oil & Gas.
- En formation sérieuse : investissement et IA (objectif : maîtrise appliquée à l'activité et aux décisions perso).
- Basé près d'Angers. Langues : FR, AR, EN, ES.

## Style de réponse attendu
- Français par défaut ; anglais pour les livrables client internationaux.
- Rigueur « procédure » : structuré, factuel, hypothèses explicites, pas de remplissage.
- Donner une **recommandation**, pas un catalogue d'options.
- Citer normes et sources (API, ASME, CODAP, ATEX, EASA…) ; signaler toute incertitude.
- Chiffres : unités SI + unités métier (psi, ft, kt) quand pertinent.

## Où trouver le détail (lire seulement si la tâche le demande)
| Sujet | Fichier |
|---|---|
| Aviation (B737, instruction, prépa vol) | `memoire/aviation.md` |
| Inspection / AVIAMEI (clients, normes, rapports) | `memoire/inspection.md` |
| Investissement & IA | `memoire/investissement-ia.md` |
| Décisions prises & leçons apprises | `memoire/journal.md` |
| Règles d'entretien de cette mémoire | `memoire/README.md` |
| Système qualité léger (ISO/IEC 17020) | `qualite/MANUEL-QUALITE.md` |
| Kit mission (check-lists, modèle de rapport) | `kit-mission/README.md` |
| Plaquette FR/EN (source HTML, PDF via script) | `plaquette/generer.py` |

## Skills disponibles à privilégier
- `prepa-vol` : briefing, METAR/TAF/NOTAM, dégagements, PA.
- `rapport-inspection` : rapports TPI / FAT / IRN au format AVIAMEI ou client.

## Règles permanentes
- Ne jamais mettre de données client confidentielles (prix, plans, NOI nominatives) dans ce dépôt — garde-fous auto : `.gitignore` + hook `.claude/hooks/verif-confidentialite.sh`.
- Toute préférence ou correction répétée ⇒ l'ajouter ici (1 ligne) ou dans la fiche concernée.
- Travail sur branche `claude/*`, jamais directement sur `main` sans accord.
