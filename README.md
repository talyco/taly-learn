# taly-learn

Installer son Mac, paramétrer Claude et construire un produit avec l'IA, du problème à la mise en ligne.

## Le déroulé

| | Étape | Ce qu'on y apprend | Durée |
|---|---|---|---|
| 1 | [Installer son Mac](01-installer-son-mac.md) | les outils du développeur | 30 min |
| 2 | [Paramétrer Claude](02-parametrer-claude.md) | les briques de Claude, les réglages de l'admin | 20 min |
| 3 | [L'approche produit](03-approche-produit.md) | quoi construire, pour qui, dans quel ordre | 20 min |
| 4 | [Le design system](04-design-system.md) | les règles visuelles partagées | 20 min |
| 5 | [Claude Design](05-claude-design.md) | maquetter et prototyper | 20 min |
| 6 | [Les bases du dev](06-bases-du-dev.md) | ce qui tourne sous le capot | 45 min |
| 7 | [Claude Code](07-claude-code.md) | construire avec un agent | 30 min |
| 8 | [Vibecoder avec méthode](08-vibecoder.md) | bien travailler avec l'IA | 20 min |
| 9 | [Les exercices](09-exercices.md) | un mini-projet de bout en bout | 1 h 30 |

On s'équipe (1, 2), on décide quoi faire (3), à quoi ça ressemble (4, 5), on construit (6, 7, 8), on pratique (9).

Les commandes à garder sous la main : [aide-memoire.md](aide-memoire.md).

## D'où ça vient

| Année | Ce qui arrive |
|---|---|
| 1969 | Unix, et avec lui le terminal qu'on utilise encore (Bell Labs) |
| 1991 | Le premier site web (Tim Berners-Lee, au CERN) et Python (Guido van Rossum) |
| 1995 | JavaScript, écrit en dix jours chez Netscape (Brendan Eich) |
| 2001 | Le Manifeste agile : livrer souvent, par petits morceaux |
| 2005 | git, créé par Linus Torvalds pour développer Linux |
| 2008 | GitHub |
| 2009 | Node.js : JavaScript sort du navigateur |
| 2011 | The Lean Startup (Eric Ries) popularise le MVP |
| 2013 | Atomic Design (Brad Frost) : penser une interface en briques |
| 2014 | Material Design (Google) et les design tokens (Salesforce) |
| 2016 | Figma : le design dans le navigateur, à plusieurs |
| 2022 | ChatGPT |
| 2023 | Claude |
| 2024 | MCP, le protocole d'Anthropic pour brancher l'IA sur des outils |
| 2025 | Claude Code, et le mot « vibe coding » (Andrej Karpathy), mot de l'année du dictionnaire Collins |
| 2026 | Claude Design |

## Démarrer

Ouvre le Terminal (Cmd + Espace, tape « Terminal », Entrée) et lance ces trois commandes, une par une :

```bash
curl -fsSL https://raw.githubusercontent.com/talyco/taly-learn/main/installer.sh -o installer.sh
```

```bash
less installer.sh
```

On lit toujours un script avant de le lancer (flèches pour défiler, `q` pour sortir).

```bash
bash installer.sh
```

## Les outils

- [Carte du disque](outils/carte-du-disque) : où part la place sur ton Mac, et ce qui peut partir sans risque.
