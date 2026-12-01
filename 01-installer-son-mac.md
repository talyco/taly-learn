# Installer son Mac

## Ce que le script installe

| Outil | À quoi ça sert |
|---|---|
| Outils en ligne de commande d'Apple | git et les compilateurs : la base dont tout le reste dépend |
| Homebrew | l'App Store du terminal : installe et met à jour les outils en une commande |
| git et GitHub CLI (`gh`) | sauvegarder ton code et l'envoyer sur GitHub |
| Node.js | faire tourner du JavaScript hors du navigateur (la plupart des projets web) |
| uv | installer Python et lancer les projets Python proprement |
| VS Code | l'éditeur : lire et modifier le code |
| Claude et Claude Code | l'app de bureau et sa version terminal, qui écrivent le code avec toi |

Il crée aussi un dossier `~/code` pour tes projets, et propose deux réglages du Finder.

## Lancer l'installation

```bash
curl -fsSL https://raw.githubusercontent.com/talyco/taly-learn/main/installer.sh -o installer.sh
```

```bash
bash installer.sh
```

- Le script demande ton mot de passe du Mac (Homebrew en a besoin). Rien ne s'affiche quand tu tapes, c'est normal.
- Il peut être relancé autant de fois que tu veux : il saute ce qui est déjà installé.
- Compte 15 à 30 minutes selon la connexion, surtout pour les outils d'Apple.

## Après le script

1. Ferme et rouvre le Terminal (pour qu'il trouve les nouveaux outils).
2. Ouvre l'app Claude et connecte-toi.
3. Dans le Terminal, tape `claude` et connecte-toi aussi.
4. Vérifie que tout répond :

```bash
git --version && node --version && gh auth status && claude --version
```

Si une ligne dit `command not found`, relance `bash installer.sh` : il reprendra là où ça a coincé.

## Ranger ses projets

Tous tes projets dans `~/code`, un dossier par projet. Jamais dans Documents ni sur le Bureau : iCloud les synchronise souvent, et il casse les projets (des milliers de petits fichiers, certains renvoyés dans le cloud quand le disque se remplit).

## Voir ce qui est caché

- Cmd + Maj + . dans le Finder affiche les fichiers cachés : ceux qui commencent par un point, comme `.env`, `.gitignore` ou le dossier `.git`.
- Pour ouvrir un dossier dans VS Code depuis le Terminal : `code .` (le point veut dire « ici »).
- Pour ouvrir le dossier courant dans le Finder : `open .`
