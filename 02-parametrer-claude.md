# Paramétrer Claude

## Les briques

| Brique | À quoi ça sert |
|---|---|
| Claude (la conversation) | écrire, analyser, réfléchir, sur claude.ai ou l'app de bureau |
| Projets | regrouper les conversations, fichiers et consignes d'un même sujet |
| Artifacts | les documents, pages et petites apps que Claude crée dans la conversation |
| Claude Design | maquettes, prototypes, présentations ([partie 5](05-claude-design.md)) |
| Cowork | Claude mène une tâche de bout en bout sur tes fichiers, depuis l'app de bureau |
| Claude Code | construire du logiciel : il lit, écrit et lance du code ([partie 7](07-claude-code.md)) |
| Connecteurs | brancher Claude sur Google Drive, Gmail, Slack, GitHub… |
| Skills | des savoir-faire en dossier (instructions, scripts, modèles) que Claude charge quand le sujet s'y prête |
| Plugins | un paquet de skills, de commandes et de connecteurs, à installer d'un coup |

## Les plans

| Plan | Pour |
|---|---|
| Free | essayer |
| Pro, Max | une personne (Max : beaucoup plus d'usage) |
| Team | une équipe : facturation commune, administration, partage interne |
| Enterprise | une grande organisation : SSO, rôles sur mesure, journaux d'audit, durée de conservation des données |

Sur Team et Enterprise, Anthropic n'entraîne pas ses modèles sur vos conversations par défaut.

## Ton compte

Pour tout le monde, dans les réglages de Claude :

- **Profil** : ton nom, ton métier et tes préférences de réponse. Claude les lit à chaque conversation : « réponds en français, court, sans jargon » s'écrit une fois, ici.
- **Capacités** : mémoire, recherche web, création de fichiers. Active ce dont tu te sers.
- **Connecteurs** : tes outils (Drive, agenda, mail). Claude n'y accède qu'avec ton accord.
- **App de bureau** : Claude, Claude Design, Cowork et Claude Code au même endroit (le script d'installation la met).

## Les rôles d'une organisation

| Rôle | Peut |
|---|---|
| Primary Owner | tout ; un seul par organisation |
| Owner | facturation, achat de sièges, rôles, connecteurs, plugins et skills |
| Admin | inviter et retirer des membres, changer leur type de siège, voir les statistiques |
| User | utiliser Claude |

## La checklist de l'admin

Sur un plan Team, dans **Organization settings**, dans cet ordre :

1. **Members** : ajouter chaque personne (« Add member »), avec son rôle et son type de siège. Le lien d'invitation est dans *Organization and access*.
2. **Les sièges** : *Standard* (les fonctions de base et Claude Code) ou *Premium* (plus d'usage), à choisir par personne dans la colonne *Tier* des membres. Seuls les Owners en achètent.
3. **Usage** : activer les crédits d'usage pour ne pas être bloqué en fin de mois, puis poser un plafond mensuel pour l'organisation et, au besoin, par personne.
4. **Connectors** : ajouter les outils de l'entreprise (Drive, Slack, GitHub…). Chaque membre s'y connecte ensuite avec son propre compte.
5. **Plugins & skills** : déposer les skills maison (un ZIP, ou une synchro depuis GitHub), puis choisir pour chacun : installé par défaut, disponible, non disponible ou obligatoire. Ils suivent dans Claude Code.
6. **Consignes, modèles, partage** : les consignes communes de l'organisation, le modèle par défaut, les modèles autorisés, qui peut partager ses projets.
7. **Claude Code** : les *Managed settings*, des règles imposées à tous (permissions, serveurs MCP, catalogues de plugins autorisés).
8. **Les statistiques** : l'usage par personne et l'adoption de Claude Code, à regarder chaque mois.

Claude Design est actif par défaut sur Team. Sur Enterprise, l'admin l'active dans *Organization settings > Artifacts*.

Le détail de chaque réglage : [l'aide d'Anthropic sur l'administration](https://support.claude.com/en/collections/9811449-admin-management).
