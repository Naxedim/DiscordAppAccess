# Discord App Access

Rend les deux applications Discord pour ordinateur utilisables avec NVDA : la nouvelle (Phoenix) et l'ancienne. Fonctionne dans toutes les langues de Discord. Demande NVDA 2025.1 ou plus récent.

## Touches

Ces touches ne marchent que dans Discord. Elles se changent dans les Gestes de commandes de NVDA, catégorie Discord.

- NVDA+F5 : relire toute la fenêtre (nouvelle application).
- NVDA+F7 : liste des titres, liens, boutons et autres éléments (nouvelle application).
- Échap : fermer la fenêtre où l'on est ; dans la zone de message, revenir en mode navigation.
- Ctrl+Fin : dans la liste des messages, après être remonté, revenir aux messages récents.
- Applications ou Maj+F10 : menu de l'élément où l'on est ; sur un mot mal écrit, les corrections.
- NVDA+alt+f : énumérer les fautes d'orthographe de la zone de message.
- NVDA+alt+p : dans un salon vocal, dire le ping.
- Ctrl+Maj+M et Ctrl+Maj+D : touches de Discord pour le micro et le son ; NVDA dit ce qui a changé.
- Ctrl+6 : ouvrir le 6e serveur, sur les claviers où cette touche donne « - » (AZERTY).
- NVDA+alt+m : revenir à la dernière option du menu (ancienne application).
- NVDA+alt+r : enregistrer un rapport sur l'élément où l'on est.
- NVDA+alt+n : activer ou désactiver le mode navigation dans Discord.

## Paramètres

Dans les paramètres de NVDA, la catégorie Discord App Access a deux options :

- Utiliser le mode navigation dans Discord (activé par défaut). Désactivé, l'extension ne fait aucune page : on se sert de l'accessibilité propre à Discord (Tab, flèches, F6), et toutes les touches de Discord lui arrivent, comme Q, R ou E sur un message. NVDA+alt+n fait la même chose.
- Chercher une mise à jour sur GitHub une fois par jour (absente quand l'extension vient de l'Add-on Store).

## Nouvelle application

- L'accessibilité propre à Discord fonctionne : F6 passe d'une zone à l'autre, Tab d'un élément à l'autre. L'extension y ajoute le mode navigation, comme avec l'ancienne application.
- Dans les fenêtres de Discord (messages épinglés, boîte de réception), le message sous le curseur de NVDA est survolé : les boutons qui n'apparaissent que sous la souris, comme « Y aller », deviennent accessibles. Discord doit être au premier plan.
- Le mode navigation marche comme sur une page web : flèches, touches de navigation rapide (H pour les messages, D pour les régions, B pour les boutons, K pour les liens, E pour les zones d'édition, I pour les éléments de liste), Entrée pour activer.
- La page suit Discord toute seule : nouveaux messages, changement de salon.
- Les anciens messages se chargent quand on arrive en haut d'un salon ; les longues listes (amis, membres) se chargent quand on arrive à leur fin.
- Entrée sur un serveur ou un message privé l'ouvre ; sur une catégorie de salons, la replie ou la déplie.
- Les mots mal écrits font jouer le son d'erreur de NVDA pendant la frappe.
- Le micro et le son sont des interrupteurs : touche X pour y aller.
- Virgule et Maj+virgule vont à la fin ou au début d'une liste ou d'un message.
- Si Discord se fige, NVDA le dit au lieu de se figer avec lui.

## Ancienne application

- Les menus contextuels sont lus en entier ; sur le volume d'un utilisateur, gauche et droite règlent le volume, haut et bas changent d'option.
- La liste des serveurs passe d'elle-même en mode formulaire.

## Mises à jour

Une fois par jour, l'extension cherche une nouvelle version sur GitHub et demande avant de l'installer. Aucune recherche si elle a été installée par l'Add-on Store.

## Signaler un problème

Appuyer sur NVDA+alt+r sur l'élément où se trouve le problème. Le rapport est enregistré dans `%APPDATA%\nvda\discordAppAccess-reports` ; les noms et les textes y sont masqués, il ne contient rien de personnel. L'envoyer avec une description sur [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Questions, idées et avis sont les bienvenus dans les [discussions](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licence

GNU General Public License version 2. Auteur : Naxedim.
