# Claude Code

Un agent de code : il lit tes fichiers, écrit, lance des commandes, regarde le résultat et recommence jusqu'à ce que ça marche. Tu décris, il exécute, tu vérifies. Sorti en février 2025.

On l'utilise dans le Terminal (`claude`), dans l'app de bureau (onglet Code), dans VS Code, ou sur le web (claude.ai/code).

## Les concepts

| Concept | Ce que c'est |
|---|---|
| Session | une conversation de travail, ouverte dans un dossier de projet |
| Contexte | tout ce que Claude a en tête : la conversation et les fichiers lus. Il est limité : `/clear` repart à neuf, `/compact` résume |
| Outils | ce que Claude sait faire : lire, chercher, modifier un fichier, lancer une commande, consulter le web |
| Permissions | Claude demande avant d'agir ; tu autorises une fois, ou toujours pour une commande donnée |
| Modes | normal (il demande), modifications acceptées (il modifie sans demander), plan (il explore et propose sans rien toucher). Maj + Tab pour changer |
| CLAUDE.md | les consignes du projet, lues au début de chaque session. `/init` en écrit un premier |
| Mémoire | ce que Claude retient d'une session à l'autre, sur toi et sur le projet |
| Points de retour | Claude garde l'état des fichiers avant chaque modification : Échap deux fois ou `/rewind` pour revenir en arrière |
| Commandes | des raccourcis qui commencent par `/` : `/init`, `/clear`, `/model`, `/resume` |
| Skills | des savoir-faire en dossier, que Claude charge quand le sujet s'y prête (faire une présentation, relire du code) |
| Sous-agents | des Claude secondaires lancés pour une tâche à part (chercher dans le code, relire), qui rendent un résumé |
| MCP | le protocole qui branche Claude sur d'autres outils : GitHub, une base de données, Figma |
| Hooks | des scripts lancés automatiquement à un moment donné, par exemple formater le code après chaque modification |
| Plugins | un paquet de skills, commandes, hooks et serveurs MCP, à installer d'un coup |
| Worktrees | plusieurs copies du même dépôt, pour faire travailler plusieurs sessions en parallèle sans qu'elles se marchent dessus |
| Réglages | le fichier `settings.json` : permissions, modèle, hooks. Ceux de l'organisation passent devant les tiens |

## Le déroulé d'une tâche

1. **Ouvrir** le projet : `cd ~/code/mon-projet`, puis `claude`.
2. **Planifier** : mode plan, décrire le besoin avec la fiche produit et la maquette, lire le plan, le corriger.
3. **Construire** : valider le plan ; Claude code, lance, teste.
4. **Vérifier** toi-même dans le navigateur.
5. **Enregistrer** : commit, ou demander à Claude de le faire.
6. **Repartir à neuf** : `/clear` avant la tâche suivante.

La méthode pour bien s'en servir : [partie 8](08-vibecoder.md).
