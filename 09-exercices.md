# Les exercices

Un mini-projet de bout en bout, dans l'ordre du parcours : une page pour une idée à toi (un outil, un service, un événement). Tout se passe dans `~/code`.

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

Retrouve ce que fait chaque ligne dans [les bases du dev](06-bases-du-dev.md). Pour nettoyer : `cd ..` puis `rm -r essai`.

## 2. Paramétrer Claude

Dans les réglages de l'app Claude : remplis ton profil (métier, préférences de réponse), active la mémoire et la recherche web, branche un connecteur (Drive ou agenda). Si tu es admin, déroule [la checklist](02-parametrer-claude.md#la-checklist-de-ladmin).

## 3. La fiche produit

Dans une conversation Claude, colle [le gabarit](03-approche-produit.md#la-fiche-produit) et écris : « Aide-moi à remplir cette fiche pour mon idée : [l'idée en deux phrases]. Pose-moi tes questions une par une. » Garde le résultat : ce sera `PRODUIT.md`.

## 4. Le design system

Dans la même conversation, avec la capture d'un site dont tu aimes le style : « Propose un design system minimal pour ce produit : un fichier `design.css` avec les tokens (couleurs, polices, espacements) et le style de cinq composants : bouton, champ, carte, titre, lien. » Garde le fichier.

## 5. La maquette dans Claude Design

Donne la fiche produit et `design.css`, puis : « Trois directions pour la page d'accueil. » Choisis-en une, commente deux éléments, retouche un texte à la main, demande la version mobile et l'écran d'erreur du formulaire. Termine par le passage de relais vers Claude Code, ou un export HTML.

## 6. Le projet dans Claude Code

```bash
mkdir ~/code/mon-idee && cd ~/code/mon-idee
git init
claude
```

Dépose `PRODUIT.md` et `design.css` dans le dossier, puis `/init` pour créer le CLAUDE.md. Passe en mode plan (Maj + Tab) : « Construis la page d'accueil d'après la maquette de Claude Design, en HTML et CSS simples, avec uniquement les tokens de design.css. » Lis le plan, valide, ouvre la page (`open index.html`), puis :

```bash
git add -A
git commit -m "Première version de la page d'accueil"
```

## 7. git, le filet de sécurité

Demande à Claude un changement que tu vas détester (« passe tout en Comic Sans rose »). Regarde `git diff`, puis annule avec `git restore .` et recharge la page : tout est revenu.

## 8. En ligne

```bash
gh repo create mon-idee --public --source . --push
```

Sur github.com, dans le dépôt : Settings > Pages > Deploy from a branch > `main` > Save. Une minute plus tard, la page a une adresse publique, affichée en haut de cette même page de réglages.

## 9. Lire le code des autres

```bash
cd ~/code
gh repo clone talyco/taly-learn
cd taly-learn/outils/carte-du-disque
python3 disk_map.py
```

La carte de ton disque s'ouvre dans le navigateur. Puis, dans ce dossier, lance `claude` et demande : « Explique-moi comment ce script mesure la taille des dossiers, sans jargon. »
