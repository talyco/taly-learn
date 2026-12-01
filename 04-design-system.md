# Le design system

Les règles et les briques visuelles d'un produit, écrites une fois et réutilisées partout. Chaque écran se ressemble et se construit vite. Avec l'IA, c'est indispensable : sans lui, chaque nouvel écran invente ses couleurs, ses tailles et ses boutons.

## Les concepts, de l'atome à la page

| Niveau | Ce que c'est | Exemples |
|---|---|---|
| Tokens (jetons) | les valeurs de base, nommées une fois | `couleur-primaire`, `police-titre`, `espace-4`, `rayon` |
| Composants | les briques d'interface, faites avec les tokens | bouton, champ, carte, menu, fenêtre |
| Variantes | les déclinaisons d'un composant | bouton principal, secondaire, discret |
| États | ce que montre un composant selon la situation | repos, survol, désactivé, chargement, erreur |
| Motifs | des assemblages de composants pour un besoin | formulaire, liste avec filtres, écran vide |
| Gabarits | la mise en page d'un type d'écran | accueil, fiche, tableau de bord |
| Règles | ce qui ne se dessine pas mais se respecte | ton des textes, contraste, grille, comportement sur mobile |

## Les notions de base

| Notion | La règle simple |
|---|---|
| Hiérarchie | un seul élément le plus important par écran, et il se voit en premier |
| Espacement | une échelle fixe (4, 8, 16, 24, 32 px), jamais de valeur au hasard |
| Typographie | une ou deux polices, quatre ou cinq tailles |
| Couleur | une couleur, un sens : la couleur principale pour agir, le rouge pour une erreur |
| Contraste | le texte se lit sur son fond : au moins 4,5 pour 1 (la norme WCAG) |
| Responsive | l'écran s'adapte du téléphone à l'ordinateur ; on dessine le mobile d'abord |
| Accessibilité | lisible, utilisable au clavier, compréhensible sans la couleur |

## Où il vit

- **Dans un outil de design** (Figma, Claude Design) : les composants dessinés.
- **Dans le code** : les tokens dans un fichier de variables CSS, les composants dans un dossier.
- **Pour l'IA** : Claude Design l'importe une fois ; Claude Code le lit dans le projet. Une ligne dans `CLAUDE.md` suffit : « utilise uniquement les tokens de `design.css` ».

Un fichier de tokens minimal :

```css
:root {
  --couleur-primaire: #1a56db;
  --couleur-texte: #111827;
  --couleur-fond: #ffffff;
  --couleur-erreur: #c81e1e;
  --police: system-ui, sans-serif;
  --espace-1: 4px;
  --espace-2: 8px;
  --espace-4: 16px;
  --espace-8: 32px;
  --rayon: 8px;
}
```

## Le déroulé

1. **Partir de l'existant** : logo, charte, site actuel, un site dont on aime le style.
2. **Fixer les tokens** : couleurs, polices, échelle d'espacement.
3. **Faire les cinq composants de base** : bouton, champ, carte, titre, lien, avec leurs états.
4. **Le brancher** dans Claude Design et dans le projet de code.
5. **S'y tenir** : un besoin nouveau donne un nouveau composant, jamais une exception dans un coin.
