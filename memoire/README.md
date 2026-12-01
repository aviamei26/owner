# Entretien de la mémoire

Principe : **chargement progressif**. `CLAUDE.md` = index court toujours chargé ; `memoire/*.md` = fiches lues à la demande.

## Règles
1. **Une info = un seul endroit.** Pas de doublon entre CLAUDE.md et les fiches.
2. **CLAUDE.md ≤ 80 lignes**, fiches ≤ 150 lignes. Au-delà : scinder ou élaguer.
3. **Format** : puces courtes, faits vérifiables, date `AAAA-MM` sur ce qui peut périmer.
4. **Pas de secrets** (mots de passe, clés API, données client confidentielles).
5. **Revue mensuelle** : supprimer l'obsolète, promouvoir dans CLAUDE.md ce qui sert à chaque session, rétrograder le reste.

## Commande type pour mettre à jour
> « Ajoute à la mémoire : … » → Claude choisit la bonne fiche, ajoute 1–3 lignes, commit.

## Garde-fous de confidentialité (automatiques)
- `.gitignore` : exclut PDF, Office, plans, photos, mails et les dossiers `confidentiel/`, `clients/`, `rapports/`, `photos/`.
- Hook `.claude/hooks/verif-confidentialite.sh` : bloque tout `git commit` lancé par Claude si les ajouts contiennent un tampon de diffusion en majuscules, un n° de NOI ou de commande, un prix ou un secret (clé d'accès, mot de passe, clé privée).
- Règle : on garde ici les **méthodes et préférences**, jamais les **données client**. Anonymiser (« Fabricant A », « Projet X ») si un exemple est utile.
