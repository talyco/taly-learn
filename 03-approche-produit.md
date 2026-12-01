# L'approche produit

Partir du problème, pas de la solution. Construire la plus petite chose qui prouve qu'on a raison, la montrer, mesurer, recommencer.

## Les concepts

| Concept | Ce que c'est |
|---|---|
| Problème | ce qui coince aujourd'hui, pour qui, et ce que ça coûte (temps, argent, clients perdus) |
| Utilisateur cible | la personne précise qui a le problème. « Tout le monde » n'est pas une cible |
| Job to be done | ce que l'utilisateur cherche à accomplir : « trouver un bureau pour dix personnes en une journée » |
| Proposition de valeur | pourquoi il choisirait ta solution plutôt que ce qu'il fait aujourd'hui |
| Parcours utilisateur | les étapes, de la découverte au résultat |
| Fonctionnalité | une chose que le produit permet de faire |
| User story | une fonctionnalité dite par l'utilisateur : « En tant que…, je veux…, pour… » |
| Critères d'acceptation | comment on sait qu'une story est finie, vérifiables un par un |
| MVP | le produit minimum viable : la plus petite version qui teste l'idée avec de vrais utilisateurs |
| Backlog | la liste ordonnée de tout ce qui reste à faire |
| Priorisation | impact contre effort : d'abord ce qui rapporte beaucoup et coûte peu |
| Itération | un cycle court : construire, montrer, mesurer, ajuster |
| Indicateur (KPI) | le chiffre qui dit si ça marche : demandes reçues, temps gagné, utilisateurs qui reviennent |
| Retours utilisateurs | ce qu'ils font compte plus que ce qu'ils disent |

## Le déroulé

1. **Le problème** en trois lignes, et pour qui.
2. **L'existant** : comment l'utilisateur fait aujourd'hui, ce que proposent les autres.
3. **Le MVP** : lister toutes les idées, en garder trois à cinq.
4. **Les user stories** du MVP, chacune avec ses critères d'acceptation.
5. **La maquette** ([Claude Design](05-claude-design.md)), montrée à trois utilisateurs avant d'écrire une ligne de code.
6. **La construction** ([Claude Code](07-claude-code.md)), story par story, jusqu'à la mise en ligne.
7. **La mesure** : l'indicateur choisi au départ, puis la décision : continuer, changer ou arrêter.

## La fiche produit

À poser à la racine du projet sous le nom `PRODUIT.md` : Claude Design et Claude Code s'en servent comme contexte.

```markdown
# Nom du produit

## Le problème
Qui, quoi, ce que ça coûte aujourd'hui.

## L'utilisateur
La personne précise, ce qu'elle cherche à accomplir.

## Le MVP
- En tant que …, je veux …, pour …
  - [ ] critère d'acceptation
  - [ ] critère d'acceptation

## Plus tard
- …

## L'indicateur
Le chiffre qui dira si ça marche, et le seuil visé.
```
