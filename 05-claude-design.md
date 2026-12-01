# Claude Design

L'outil d'Anthropic pour créer du visuel avec Claude : maquettes, prototypes cliquables, présentations, one-pagers. Sorti en avril 2026, sur les plans payants. Il est sur claude.ai/design, dans la barre latérale de l'app de bureau, et dans n'importe quelle conversation, Claude Code compris.

## Les concepts

| Concept | Ce que c'est |
|---|---|
| Design system | importé une fois (dépôt GitHub, fichiers de design, documents) ; Claude vérifie chaque création contre lui avant de la montrer |
| Contexte | ce que tu lui donnes : une demande, des captures, des documents, un site existant, du code |
| Directions | plusieurs pistes pour un même écran, pour choisir avant d'affiner |
| Commentaire | une remarque posée sur un élément précis de la maquette |
| Édition directe | modifier un texte, déplacer, redimensionner, aligner, sur le canevas |
| Réglages en direct | des curseurs pour ajuster espacements, couleurs et mise en page ; Claude peut en créer sur mesure |
| Prototype | une maquette qui se clique, construite en code |
| Partage | un lien interne à l'organisation, en lecture ou en édition |
| Export | PDF, PowerPoint, HTML, Canva |
| Passage de relais (handoff) | un paquet qui contient tout, que Claude Code reprend pour coder au lieu de repartir d'une capture d'écran |

Côté Claude Code, deux commandes font le lien : `/design-sync` fait entrer le design system de ton code dans Claude Design, `/design` crée, modifie et synchronise un projet de design depuis le terminal.

## Le déroulé

1. **Brancher le design system**, une fois ([partie 4](04-design-system.md)).
2. **Donner le contexte** : la fiche produit, l'utilisateur, des contenus réels (pas de faux texte).
3. **Demander trois directions** pour l'écran principal, en garder une.
4. **Affiner** : commentaires, édition directe, curseurs.
5. **Penser à tous les états** : écran vide, chargement, erreur, version mobile. Une maquette ne montre souvent que le cas où tout va bien.
6. **Montrer** le lien à deux ou trois utilisateurs, noter leurs réactions.
7. **Passer le relais** à Claude Code ([partie 7](07-claude-code.md)).

## Bon à savoir

- Claude Design partage les limites d'usage du plan avec le reste de Claude, Claude Code compris.
- Sur Team et Enterprise, les liens se partagent dans l'organisation par défaut.
