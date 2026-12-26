# Discord App Access

Rend les deux applications Discord pour ordinateur utilisables avec NVDA : la nouvelle (Phoenix) et l'ancienne. Fonctionne dans toutes les langues de Discord. Demande NVDA 2025.1 ou plus récent.

## Deux façons d'utiliser Discord

Dans Discord, NVDA+alt+n passe de l'une à l'autre, à tout moment ; NVDA dit laquelle est active. Le choix est gardé quand NVDA redémarre.

- La façon de l'extension (par défaut) : le mode navigation, comme sur une page web, avec toutes les améliorations décrites plus bas.
- La façon propre à Discord : l'extension ne fait aucune page. On se déplace avec les touches de Discord (Tab, flèches, F6), et tous les raccourcis de Discord lui arrivent, comme Q, R ou E sur un message.

Le même choix se trouve dans les paramètres de NVDA, catégorie Discord App Access : « Utiliser le mode navigation dans Discord ».

## Touches

Ces touches ne marchent que dans Discord. Elles se changent dans les Gestes de commandes de NVDA, catégorie Discord.

- NVDA+F5 : relire toute la fenêtre (nouvelle application).
- NVDA+F7 : liste des titres, liens, boutons et autres éléments (nouvelle application).
- Échap : fermer la fenêtre où l'on est ; dans la zone de message, revenir en mode navigation.
- Ctrl+Fin : dans la liste des messages, aller au dernier message.
- Applications ou Maj+F10 : menu de l'élément où l'on est ; sur un mot mal écrit, les corrections.
- NVDA+alt+f : énumérer les fautes d'orthographe de la zone de message.
- NVDA+alt+p : dans un salon vocal, dire le ping ; deux appuis : aussi la moyenne et la perte de paquets.
- Ctrl+Maj+M et Ctrl+Maj+D : touches de Discord pour le micro et le son ; NVDA dit ce qui a changé.
- Ctrl+6 : ouvrir le 6e serveur, sur les claviers où cette touche donne « - » (AZERTY).
- NVDA+alt+m : revenir à la dernière option du menu (ancienne application).
- NVDA+alt+r : enregistrer un rapport anonyme sur l'élément où l'on est.
- NVDA+alt+n : passer de la façon de l'extension à celle de Discord, et inversement (mode navigation activé ou désactivé).

## Paramètres

Dans les paramètres de NVDA, la catégorie Discord App Access a trois options :

- Utiliser le mode navigation dans Discord (activé par défaut). Désactivé, l'extension ne fait aucune page : on se sert de l'accessibilité propre à Discord (Tab, flèches, F6), et toutes les touches de Discord lui arrivent, comme Q, R ou E sur un message. NVDA+alt+n fait la même chose.
- Chercher une mise à jour sur GitHub une fois par jour (absente quand l'extension vient de l'Add-on Store).
- Proposer aussi les préversions (désactivée par défaut ; absente quand l'extension vient de l'Add-on Store). Les préversions sont des versions d'essai publiées sur GitHub avant la version officielle. Elles sont moins testées et peuvent avoir plus de bugs que les versions stables.

## Nouvelle application

- L'accessibilité propre à Discord fonctionne : F6 passe d'une zone à l'autre, Tab d'un élément à l'autre. L'extension y ajoute le mode navigation, comme avec l'ancienne application.
- Dans les fenêtres de Discord (messages épinglés, boîte de réception), le message sous le curseur de NVDA est survolé : les boutons qui n'apparaissent que sous la souris, comme « Y aller », deviennent accessibles. Discord doit être au premier plan.
- Le mode navigation marche comme sur une page web : flèches, touches de navigation rapide (H pour les messages, D pour les régions, B pour les boutons, K pour les liens, E pour les zones d'édition, I pour les éléments de liste), Entrée pour activer.
- La page suit Discord toute seule : nouveaux messages, changement de salon.
- Au changement de salon, le focus va dans le champ pour écrire ; là où l'on ne peut pas écrire, le curseur va sur le dernier message.
- Les anciens messages se chargent quand on arrive en haut d'un salon ; les longues listes (amis, membres) se chargent quand on arrive à leur fin.
- Entrée sur un serveur ou un message privé l'ouvre ; sur une catégorie de salons, la replie ou la déplie.
- Les mots mal écrits font jouer le son d'erreur de NVDA pendant la frappe.
- Le micro et le son sont des interrupteurs : touche X pour y aller.
- Virgule et Maj+virgule vont à la fin ou au début d'une liste ou d'un message.
- Si Discord se fige, NVDA le dit au lieu de se figer avec lui.

## Ancienne application

- Les menus contextuels sont lus en entier ; sur le volume d'un utilisateur, gauche et droite règlent le volume, haut et bas changent d'option.
- La liste des serveurs passe d'elle-même en mode formulaire.
- Au changement de salon, le focus va dans le champ pour écrire, plus sur la liste des membres.

## Mises à jour

Une fois par jour, l'extension cherche une nouvelle version sur GitHub et demande avant de l'installer. Avec « Proposer aussi les préversions » coché, elle propose aussi les versions d'essai, et le dit dans sa question. Les préversions sont moins testées et peuvent avoir plus de bugs que les versions stables. Aucune recherche si elle a été installée par l'Add-on Store : c'est le Store qui la met à jour.

## Signaler un problème

Appuyer sur NVDA+alt+r sur l'élément où se trouve le problème. Le rapport est enregistré dans `%APPDATA%\nvda\discordAppAccess-reports`. Il est anonyme : les noms de personnes, de serveurs et de salons, les messages et les nombres sont remplacés par des codes neutres (m1, m2, 0) avant l'enregistrement. L'envoyer avec une description sur [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Questions, idées et avis sont les bienvenus dans les [discussions](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licence

GNU General Public License version 2. Auteur : Naxedim.
