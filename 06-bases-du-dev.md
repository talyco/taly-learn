# Les bases du dev

L'IA écrit le code. Ton travail : savoir où tu es, ce qui tourne, ce qui a changé, et comment revenir en arrière. Ces neuf notions suffisent pour ça.

## 1. Le terminal

Une fenêtre où l'on tape des commandes au lieu de cliquer.

| Commande | Effet |
|---|---|
| `pwd` | où je suis |
| `ls` | ce qu'il y a ici |
| `cd mon-projet` | entrer dans un dossier |
| `cd ..` | remonter d'un cran |
| `cd ~/code` | aller dans ton dossier de code, d'où que tu sois |
| `open .` | ouvrir le dossier courant dans le Finder |
| `code .` | l'ouvrir dans VS Code |

Trois réflexes : Tab complète les noms (tape `cd mon` puis Tab), la flèche du haut rappelle la commande précédente, Ctrl + C arrête ce qui tourne.

Les chemins se lisent comme une adresse : `~` est ton dossier perso, `.` le dossier où tu es, `..` celui du dessus. `~/code/mon-site/index.html`, c'est le fichier `index.html` du dossier `mon-site` de ton dossier `code`.

## 2. Un projet, c'est un dossier

Tout ce qui concerne un projet vit dans un seul dossier. Ce qu'on y croise :

| Fichier | Rôle |
|---|---|
| `index.html`, `style.css` | la page et son apparence |
| `*.js`, `*.ts` | JavaScript (TypeScript : du JavaScript qui vérifie les types) |
| `*.py` | Python |
| `package.json` | la fiche d'un projet JavaScript : son nom, ses dépendances, ses commandes |
| `node_modules/` | les dépendances téléchargées : énorme, jamais modifié à la main, jamais envoyé sur GitHub |
| `README.md` | le mode d'emploi du projet, écrit en Markdown |
| `CLAUDE.md` | les consignes du projet pour Claude |
| `.env` | les secrets (clés d'API, mots de passe) : jamais sur GitHub |
| `.gitignore` | ce que git doit ignorer (`node_modules`, `.env`) |

## 3. Ce qui tourne où

- **Le front** : ce qui s'affiche dans le navigateur (HTML, CSS, JavaScript). Le visiteur peut tout lire, donc jamais de secret dedans.
- **Le back** (serveur) : du code qui tourne sur une machine à part. Il garde les secrets et parle à la base de données.
- **La base de données** : là où les données restent quand on ferme la page.
- **L'API** : la porte par laquelle deux logiciels se parlent. Le front demande « les annonces de Paris », le back répond avec des données (souvent en JSON).
- **Le framework** : une boîte à outils qui impose une organisation au code (React, Next.js, Astro pour le web). On en choisit un et on s'y tient.

En local, un projet se lance avec une commande (souvent `npm run dev`) et répond sur une adresse comme `http://localhost:3000`. `localhost`, c'est ton Mac ; `3000`, le port, une porte d'entrée parmi d'autres. Ça ne marche que tant que la commande tourne dans le Terminal, et personne d'autre que toi ne le voit.

## 4. Les dépendances

Personne n'écrit tout : un projet emprunte des briques écrites par d'autres, les paquets.

- `npm install` lit `package.json` et télécharge les briques dans `node_modules`. À relancer après avoir récupéré un projet, ou quand l'IA ajoute un paquet.
- `npm run dev`, `npm run build` : des raccourcis définis dans la partie `scripts` de `package.json`.
- En Python : `uv run script.py` installe ce qu'il faut et lance le script.

Un `node_modules` cassé se supprime et se réinstalle sans risque : `rm -rf node_modules && npm install`.

## 5. Les secrets

Une clé d'API, c'est un mot de passe : qui l'a peut dépenser ton argent ou lire tes données.

- Elle va dans `.env`, et `.env` est listé dans `.gitignore`.
- Jamais dans le code, jamais dans un message à l'IA, jamais sur une capture d'écran.
- Une clé publiée par erreur sur GitHub est grillée, même effacée une minute après : on la révoque et on en crée une neuve.

## 6. git, la machine à remonter le temps

git prend une photo de ton projet chaque fois que tu le lui demandes. Avec l'IA, c'est ton filet de sécurité : si elle casse tout, tu reviens à la dernière photo.

| Mot | Ce que c'est |
|---|---|
| dépôt (repo) | le dossier du projet avec tout son historique |
| commit | une photo du projet, avec une phrase qui dit ce qui a changé |
| branche | une copie de travail pour essayer sans toucher à la version qui marche |
| push, pull | envoyer tes commits sur GitHub, récupérer ceux des autres |
| clone | télécharger un dépôt depuis GitHub |

Le cycle de base :

```bash
git status                  # qu'est-ce qui a changé ?
git diff                    # le détail, ligne par ligne
git add -A                  # tout mettre dans la prochaine photo
git commit -m "Ajoute le formulaire de contact"
git push                    # envoyer sur GitHub
```

Pour revenir à la dernière photo : `git restore .` (les modifications non commitées sont perdues, sans retour).

La règle d'or : un commit dès que quelque chose marche. Tu peux aussi dire à Claude « commit ».

## 7. Lire une erreur

Une erreur dit quoi et où. Elle fait peur parce qu'elle est longue, mais seules deux ou trois lignes comptent.

- Lis le type et le message : `TypeError`, `ModuleNotFoundError`, `404`, suivis d'une phrase.
- Cherche un nom de fichier suivi d'un numéro : `app.js:42`, c'est la ligne 42 du fichier `app.js`.
- Les erreurs d'une page web s'affichent dans la console du navigateur : Cmd + Option + I, onglet Console.
- Pour l'IA : colle l'erreur entière, pas un résumé, et dis ce que tu faisais juste avant.

| Message | Ce que ça veut dire |
|---|---|
| `command not found` | l'outil n'est pas installé, ou le Terminal n'a pas été rouvert depuis |
| `No such file or directory` | tu n'es pas dans le bon dossier (vérifie avec `pwd`) |
| `Cannot find module`, `ModuleNotFoundError` | les dépendances ne sont pas installées (`npm install`) |
| `address already in use` | le projet tourne déjà dans un autre Terminal |
| `Permission denied` | pas le droit. Ne réponds pas par `sudo` sans comprendre pourquoi |

## 8. Mettre en ligne

En local, toi seul vois le projet. Pour lui donner une adresse publique, on le déploie :

- un site simple (HTML, CSS, JavaScript) : GitHub Pages, Cloudflare Pages ou Netlify, gratuits ;
- une app avec un serveur : Vercel, Cloudflare Workers, Render.

Le schéma est presque toujours le même : le code est sur GitHub, l'hébergeur le récupère à chaque `git push` et met le site à jour. Les secrets ne passent pas par GitHub : ils se saisissent dans les réglages de l'hébergeur (les « variables d'environnement »).

## 9. Ce qu'on modifie où

Un projet en ligne existe en trois exemplaires, plus ses données :

| Où | Ce que c'est | Ce qu'on y modifie |
|---|---|---|
| Ton Mac | ta copie de travail | le code, avec Claude |
| GitHub | la copie de référence, avec tout l'historique | rien à la main : on y envoie ses commits |
| L'hébergeur | la version que voient les visiteurs | rien : elle se refait à partir de GitHub |
| La base de données, le CMS | les contenus : textes, annonces, comptes | depuis l'interface d'administration, pas dans le code |

Le sens est toujours le même : ton Mac, puis GitHub, puis en ligne. Une retouche faite directement sur le serveur saute au déploiement suivant.

Deux questions avant de demander quelque chose à Claude :

- **Code ou contenu ?** La mise en page, un bouton, un calcul, c'est du code. Un texte, un prix, une annonce, c'est souvent du contenu, qui se change dans l'administration sans toucher au code.
- **Suis-je sur la dernière version ?** `git pull` avant de commencer, surtout si d'autres travaillent sur le projet.
