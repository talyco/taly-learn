# Aide-mémoire

## Terminal

| Commande | Effet |
|---|---|
| `pwd` | où je suis |
| `ls` | ce qu'il y a ici (`ls -a` montre aussi les fichiers cachés) |
| `cd dossier`, `cd ..`, `cd ~` | entrer, remonter, revenir chez soi |
| `mkdir nom` | créer un dossier |
| `cat fichier` | afficher un fichier |
| `rm fichier`, `rm -r dossier` | supprimer, sans passer par la corbeille |
| `open .`, `code .` | ouvrir ici dans le Finder, dans VS Code |
| `clear` | nettoyer l'écran |
| Tab | compléter un nom |
| Flèche du haut | commande précédente |
| Ctrl + C | arrêter ce qui tourne |

## git

| Commande | Effet |
|---|---|
| `git status` | ce qui a changé |
| `git diff` | le détail des changements |
| `git add -A` puis `git commit -m "message"` | prendre une photo |
| `git log --oneline` | l'historique des photos |
| `git restore .` | annuler les modifications non commitées |
| `git switch -c essai` | créer une branche « essai » et y aller |
| `git switch main` | revenir sur la branche principale |
| `git push`, `git pull` | envoyer sur GitHub, récupérer depuis GitHub |
| `gh repo clone compte/projet` | télécharger un dépôt |

## Projets JavaScript

| Commande | Effet |
|---|---|
| `npm install` | installer les dépendances |
| `npm run dev` | lancer le projet en local |
| `npm run build` | préparer la version à mettre en ligne |

## Claude Code

| Geste | Effet |
|---|---|
| `claude` | lancer Claude dans le dossier courant |
| `claude -c` | reprendre la dernière conversation |
| `/init` | créer le fichier CLAUDE.md du projet |
| `/clear` | repartir d'une conversation vide |
| `/compact` | résumer la conversation pour libérer de la place |
| `/model` | changer de modèle |
| `/design` | créer, modifier ou synchroniser un projet Claude Design |
| Maj + Tab | changer de mode : normal, modifications acceptées, plan |
| Échap | interrompre Claude |
| Échap deux fois, ou `/rewind` | revenir à un point précédent |
| `@fichier` | désigner un fichier précis |
| `!commande` | lancer une commande du Terminal sans quitter Claude |

## Homebrew

| Commande | Effet |
|---|---|
| `brew install nom` | installer un outil |
| `brew install --cask nom` | installer une app |
| `brew upgrade` | tout mettre à jour |
| `brew list` | ce qui est installé |
