# Discord App Access

Discord App Access est une extension NVDA qui rend les deux applications Discord pour ordinateur plus faciles à utiliser avec un lecteur d'écran :

- la **nouvelle application**, écrite en Rust (Discord l'appelle Phoenix ; elle se choisit dans Paramètres > Phoenix) ;
- l'**ancienne application**, construite sur Chromium.

Elle marche dans toutes les langues de Discord : elle s'appuie sur la structure des applications, jamais sur leurs textes. Ses propres messages et ce guide existent dans les 30 langues de Discord.

## Installation

1. Téléchargez le fichier `.nvda-addon` depuis la [dernière publication](https://github.com/Naxedim/DiscordAppAccess/releases/latest), ou installez l'extension depuis l'Add-on Store de NVDA.
2. Ouvrez le fichier et confirmez : NVDA installe l'extension et propose de redémarrer.
3. Si vous utilisiez l'ancienne extension « Discord Phoenix Access » ou « discordAccess », désinstallez-la : Discord App Access fait tout ce qu'elle faisait.

L'extension demande NVDA 2025.1 ou plus récent.

## Nouvelle application (Phoenix)

La nouvelle application ne donne à NVDA aucune page web : sans cette extension, il n'y a pas de mode navigation du tout. L'extension en fabrique un, sur le modèle de Discord ouvert dans un navigateur, avec les mêmes titres, régions, listes et rôles.

### Lire la fenêtre

- Le mode navigation marche comme sur une page web : les flèches lisent la fenêtre, les touches de navigation rapide marchent (H pour chaque message, D pour les régions, B pour les boutons, K pour les liens, E pour les zones d'édition, F pour les champs de formulaire, I pour les éléments de liste), NVDA+F7 donne la liste des éléments, Entrée active, Maj avec les flèches sélectionne du texte.
- NVDA+F5 relit toute la fenêtre.
- La page suit Discord : quand vous changez de salon et quand de nouveaux messages arrivent, sans rien faire.
- Chaque message est un élément de liste ; son en-tête (auteur et heure) est un titre de niveau 3. Un message qui suit un autre de la même personne commence par son heure.
- La boîte de réception, les paramètres, la Soundboard et le partage d'écran sont des boîtes de dialogue, avec les titres de la page web.
- Entrée sur un serveur ou un message privé l'ouvre ; Entrée sur une catégorie de salons la replie ou la déplie.
- Échap ferme la boîte de dialogue où vous êtes, même quand Discord a laissé son focus ailleurs. Dans la zone d'écriture, Échap revient au mode navigation.

### Messages

- Quand vous arrivez aux premiers messages d'un salon, les plus anciens se chargent.
- Une fois remonté, un bouton « Aller aux messages récents » suit le dernier message chargé, et Ctrl+Fin dans la liste des messages fait de même : Discord redescend jusqu'aux messages récents et le curseur va sur le dernier. Ailleurs, Ctrl+Fin reste la touche de NVDA.
- Les listes d'amis, de messages privés et de membres chargent la suite de leurs éléments quand vous arrivez au bout.

### Écrire et orthographe

La nouvelle application ne dit pas à NVDA quels mots sont faux. L'extension se sert du correcteur de Windows (celui d'Edge et de Word), dans la langue de NVDA, ou celle de Windows si celle de NVDA n'a pas de dictionnaire.

- Dans la zone d'écriture, NVDA joue son son de faute quand vous tapez un mot faux, et lit les fautes comme dans un navigateur.
- NVDA+alt+f énumère les fautes d'orthographe de la zone.
- La touche Applications sur un mot faux ouvre un menu : les corrections, Ignorer, Ajouter au dictionnaire et le menu de Discord.

### Menus et interrupteurs

- La touche Applications et Maj+F10 ouvrent le menu de l'élément où vous êtes (la nouvelle application ouvre le menu de l'élément sous la souris).
- Dans les menus, les flèches ne restent plus bloquées sur les cases à cocher ; la flèche gauche dans un sous-menu revient à l'option qui l'a ouvert.
- Micro et son sont des interrupteurs (touche X). Ctrl+Maj+M et Ctrl+Maj+D, les touches de Discord, disent ce qui a changé.
- Les boutons caméra, partage d'écran et activité disent ce qu'ils font.

### Vocal

- Dans un salon vocal, NVDA+alt+p dit la latence moyenne, la dernière latence et la perte de paquets. L'extension ouvre la fenêtre des détails de la voix, la lit et la referme.

### Serveurs

- Ctrl+6 ouvre le 6e élément de la liste des serveurs sur les claviers où cette touche donne « - » (AZERTY français) : la nouvelle application ne le fait pas elle-même.

## Ancienne application

- Les menus contextuels (touche Applications sur une personne, un salon ou un message) sont lus en entier, y compris ce que Discord laisse hors du nom de l'option ; une option qui ouvre un sous-menu le dit.
- Sur le volume d'un utilisateur, les flèches gauche et droite règlent le volume, haut et bas passent aux autres options du menu.
- Quand Discord laisse tomber le focus sur la page alors qu'un menu est encore ouvert, le focus revient à la dernière option. NVDA+alt+m le fait à la main.
- La liste des serveurs passe d'elle-même en mode formulaire : un serveur par ligne.
- Les boutons caméra, partage d'écran et activité disent ce qu'ils font.

## Touches

Toutes ces touches ne marchent que dans Discord. Elles se changent dans les Gestes de commandes de NVDA, catégorie Discord.

| Touche | Action |
| --- | --- |
| NVDA+F5 | Nouvelle application : relire toute la fenêtre |
| NVDA+F7 | Nouvelle application : liste des éléments (titres, liens, boutons...) |
| Échap | Nouvelle application : fermer la boîte de dialogue où vous êtes ; dans la zone d'écriture, retour au mode navigation |
| Ctrl+Fin | Nouvelle application, dans la liste des messages après être remonté : retour aux messages récents |
| Applications, Maj+F10 | Nouvelle application : menu de l'élément où vous êtes ; sur un mot faux, les corrections |
| NVDA+alt+f | Énumérer les fautes d'orthographe de la zone d'écriture |
| NVDA+alt+p | Nouvelle application, dans un salon vocal : dire le ping de la connexion |
| Ctrl+Maj+M, Ctrl+Maj+D | Nouvelle application : touches de Discord pour le micro et le son ; NVDA dit ce qui a changé |
| Ctrl+6 | Nouvelle application, claviers où cette touche donne « - » : ouvrir le 6e élément de la liste des serveurs |
| NVDA+alt+m | Ancienne application : revenir à la dernière option du menu |
| NVDA+alt+r | Écrire un rapport sur l'élément en cours, dans les deux applications |

## Mises à jour

Une fois par jour, l'extension cherche une nouvelle version sur GitHub et demande avant de l'installer : Installer maintenant, Demain (aussi Échap) ou Me le rappeler dans 7 jours. Cette recherche est coupée quand l'extension vient de l'Add-on Store de NVDA, qui gère lui-même les mises à jour. Une touche pour chercher à la main peut être choisie dans les Gestes de commandes de NVDA, catégorie Discord.

## Ce que l'extension fait à votre place

La nouvelle application ne donne à NVDA aucun moyen pour certaines actions. Dans ces cas-là seulement, l'extension agit comme un utilisateur, dans la fenêtre de Discord :

- **Molette de la souris** : charger les anciens messages, revenir aux récents, charger la suite d'une liste, rendre visible un élément d'une liste avant d'ouvrir son menu. La molette est un message envoyé à la fenêtre de Discord : le pointeur de la souris ne bouge pas.
- **Clic droit** : la touche Applications et Maj+F10 ouvrent le menu de l'élément où vous êtes par un clic droit à sa place.
- **Touches** : remplacer un mot faux tape la correction, par des messages envoyés à la fenêtre de Discord, pas de vraies touches. Entrée est envoyée pour ouvrir un serveur, un message privé, un bouton à menu ou une fenêtre ; Échap est envoyée après avoir remis le focus dans une boîte de dialogue, pour que Discord la ferme.

Partout où la nouvelle application offre un moyen d'UI Automation, l'extension s'en sert et n'envoie rien. Dans l'ancienne application, l'extension ne fait que transmettre vos propres touches à Discord.

## Vie privée et réseau

La seule connexion est la recherche quotidienne de mise à jour sur les publications GitHub de cette extension (aucune quand elle vient de l'Add-on Store). Rien n'est collecté ni envoyé nulle part.

## Signaler un problème

1. Allez sur l'élément où le problème arrive et appuyez sur NVDA+alt+r : l'extension écrit un rapport et dit « Rapport Discord enregistré ».
2. Les rapports sont dans le dossier `%APPDATA%\nvda\discordAppAccess-reports`. Ils peuvent contenir des noms de personnes, de serveurs et de salons : relisez-les avant de les partager.
3. Ouvrez un ticket sur [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) avec le rapport et ce que vous avez fait.

## Autres extensions

Discord App Access fonctionne avec l'extension Discord Message Hotkeys : NVDA ne charge qu'un module pour Discord, alors cette extension met le sien en premier et se construit sur l'autre, dont les touches continuent de marcher. Aucune autre application ni aucune autre extension n'est touchée.

## Licence

Licence publique générale GNU version 2. Auteur : Naxedim.
