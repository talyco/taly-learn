# Les exercices

Dans l'ordre, 10 à 20 minutes chacun. Tout se passe dans `~/code`.

## 1. Le terminal à la main

```bash
cd ~/code
mkdir essai
cd essai
pwd
echo "Bonjour" > note.txt
ls
cat note.txt
open .
```

Retrouve ce que fait chaque ligne dans [02-les-bases.md](02-les-bases.md). Pour nettoyer : `cd ..` puis `rm -r essai`.

## 2. Une première page avec Claude

```bash
mkdir ~/code/compte-a-rebours && cd ~/code/compte-a-rebours
claude
```

Demande : « Crée une page HTML qui affiche en grand un compte à rebours jusqu'au 1er janvier. Jolie, un seul fichier, sans dépendances. » Puis ouvre-la depuis un autre Terminal : `open index.html`.

Ensuite : « Explique-moi les trois parties de ce fichier. »

## 3. git, le filet de sécurité

Dans le même dossier :

```bash
git init
git add -A
git commit -m "Première version du compte à rebours"
```

Demande à Claude un changement que tu vas détester (« passe tout en Comic Sans rose »). Regarde `git diff`, puis annule avec `git restore .` et recharge la page : tout est revenu.

## 4. Le mode plan

Maj + Tab jusqu'au mode plan, puis : « Ajoute un champ pour choisir la date cible, gardée même si je recharge la page. » Lis le plan, pose une question dessus, valide. Vérifie dans le navigateur, puis commite.

## 5. En ligne

```bash
gh repo create compte-a-rebours --public --source . --push
```

Sur github.com, dans le dépôt : Settings > Pages > Deploy from a branch > `main` > Save. Une minute plus tard, la page a une adresse publique, affichée en haut de cette même page de réglages.

## 6. Lire le code des autres

```bash
cd ~/code
gh repo clone talyco/taly-learn
cd taly-learn/outils/carte-du-disque
python3 disk_map.py
```

La carte de ton disque s'ouvre dans le navigateur. Puis, dans ce dossier, lance `claude` et demande : « Explique-moi comment ce script mesure la taille des dossiers, sans jargon. »
