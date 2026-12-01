# Carte du disque

Où part la place sur ton Mac, et ce qui peut partir.

```bash
python3 disk_map.py
```

Le scan dure une à deux minutes, puis une page s'ouvre dans le navigateur :

- une carte cliquable du disque, par catégorie (documents, code, IA, caches, apps) ;
- des recommandations, séparées entre « sûr » (des caches que les outils recréent seuls) et « à vérifier » ;
- un script de nettoyage construit à partir de ce que tu coches.

Rien n'est supprimé par l'outil : tu copies le script, tu le relis, tu le lances toi-même.

Pour que le scan voie aussi Photos, Mail et Messages : Réglages Système > Confidentialité et sécurité > Accès complet au disque, et autorise le Terminal.

## Options

```bash
python3 disk_map.py --save-scan scan.json   # garde aussi le scan brut
python3 disk_map.py --from-scan scan.json   # refait la page sans rescanner
python3 disk_map.py --no-open               # n'ouvre pas la page à la fin
```

Python 3.9 ou plus, aucune dépendance à installer.

La page générée (`carte-du-disque.html`) contient les noms de tes dossiers : elle reste sur ton Mac, `.gitignore` l'empêche de partir sur GitHub.
