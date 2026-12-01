# Vibecoder avec méthode

Tu es le chef de projet, Claude est le développeur. Il code vite ; c'est toi qui sais ce qu'il faut construire, et c'est toi qui vérifies.

## Avant de demander

- **Décris le résultat, pas la technique.** « Une page où je colle ma liste de courses et qui la trie par rayon » plutôt que « fais un composant React avec un état ».
- **Donne le contexte** : pour qui, sur quel appareil, ce qui existe déjà, ce qui compte (rapide, joli, simple).
- **Montre** : une capture d'écran glissée dans la conversation, un site qui fait déjà ce que tu veux, l'erreur complète.
- **Un sujet par demande.** Trois fonctionnalités dans un message, c'est trois occasions pour l'une de partir de travers.

## Pendant

- **Le plan d'abord**, dès que ça dépasse une petite retouche. Dans Claude Code, Maj + Tab passe en mode plan : Claude explore et propose sans rien toucher. Tu relis, tu corriges, tu valides.
- **Petits pas** : une étape, tu vérifies, tu commites, étape suivante.
- **Lis ce qu'il veut lancer.** Claude demande la permission avant une commande. `rm -rf`, `sudo`, un script téléchargé, un dossier hors du projet : demande d'abord à quoi ça sert.
- **Échap** interrompt Claude dès qu'il part dans la mauvaise direction, sans attendre la fin.

## Après

- **Vérifie toi-même** : ouvre la page, clique partout, essaie sur ton téléphone. « C'est fait » ne vaut pas preuve.
- **Regarde ce qui a changé**, au moins la liste des fichiers : si une retouche sur un bouton a touché douze fichiers, demande pourquoi.
- **Commite** dès que ça marche.

## Quand ça tourne en rond

Trois essais ratés sur le même bug : arrête de reformuler la même demande.

1. Reviens à ce qui marchait : `git restore .`, ou Échap deux fois dans Claude Code pour repartir d'un message précédent.
2. Ouvre une conversation neuve (`/clear`) : un long historique d'échecs embrouille l'IA.
3. Redécris tout depuis le début : ce que tu attends, ce qui se passe, l'erreur exacte, ce qui a déjà été essayé.
4. Demande la cause avant le correctif : « Ne corrige rien. Explique-moi pourquoi ça arrive. »

## Le fichier CLAUDE.md

À la racine du projet, Claude le lit au début de chaque conversation. `/init` en crée un premier.

On y écrit ce qu'on ne veut pas répéter : comment lancer le projet, les choix faits (langage, style), les erreurs à ne plus refaire. Chaque fois que tu corriges Claude deux fois sur le même point, ajoute une ligne.

## Apprendre en vibecodant

L'IA est aussi un prof patient. Quelques questions qui font progresser :

- « Explique-moi ce fichier comme à un débutant, bloc par bloc. »
- « Pourquoi tu as fait comme ça plutôt que plus simple ? »
- « Qu'est-ce qui casserait si je supprimais cette ligne ? »
- « Quelles sont les trois choses à comprendre dans ce projet ? »

Une question comme ça par jour, et dans un mois tu lis le code.

## Mieux demander

| Plutôt que | Écris |
|---|---|
| « Ça marche pas » | « Quand je clique sur Envoyer, rien ne se passe. La console dit `TypeError: form is null at contact.js:18`. Ça marchait avant que tu ajoutes la vérification de l'email. » |
| « Fais-moi un site » | « Un site d'une page pour mon activité : qui je suis, trois offres avec leur prix, un formulaire de contact. Sobre, lisible sur téléphone. Propose un plan avant de coder. » |
| « Améliore le design » | « Le titre est trop petit sur téléphone et les boutons n'ont pas tous la même couleur. Aligne-les sur le bouton bleu de l'accueil. » |
