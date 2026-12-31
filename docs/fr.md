# Discord App Access

Rend les deux applications Discord pour ordinateur utilisables avec NVDA : la nouvelle (Phoenix) et l'ancienne. Fonctionne dans toutes les langues de Discord. Demande NVDA 2025.1 ou plus récent.

## Deux façons d'utiliser Discord

Dans la nouvelle application, NVDA+alt+n passe de l'une à l'autre, à tout moment ; NVDA dit laquelle est active. Le choix est gardé quand NVDA redémarre.

- La façon de l'extension (par défaut) : le mode navigation, comme sur une page web, avec toutes les améliorations décrites plus bas.
- La façon propre à Discord : l'extension ne fait aucune page. On se déplace avec les touches de Discord (Tab, flèches, F6), et tous les raccourcis de Discord lui arrivent, comme Q, R ou E sur un message.

Le même choix se trouve dans les paramètres de NVDA, catégorie Discord App Access : « Utiliser le mode navigation dans la nouvelle application Discord ». L'ancienne application est déjà une page web : elle garde toujours le mode navigation, et NVDA+espace y suffit pour se servir des touches de Discord.

## Touches

Ces touches ne marchent que dans Discord. Celles qui commencent par NVDA+alt se changent : depuis Discord, ouvrir le menu NVDA, Préférences, Gestes de commandes, catégorie Discord.

- NVDA+F5 : relire toute la fenêtre (nouvelle application).
- NVDA+F7 : liste des titres, liens, boutons et autres éléments (nouvelle application).
- Échap : fermer la fenêtre où l'on est ; dans la zone de message, revenir en mode navigation.
- Ctrl+Fin : dans la liste des messages, aller au dernier message.
- Applications ou Maj+F10 : menu de l'élément où l'on est ; sur un mot mal écrit, les corrections.
- NVDA+alt+f : énumérer les fautes d'orthographe de la zone de message.
- NVDA+alt+p : dans un salon vocal, dire le ping ; deux appuis : aussi la moyenne et la perte de paquets (nouvelle application).
- NVDA+alt+i : lire le dernier message, puis les précédents ; NVDA+alt+o revient vers le dernier. On reste où l'on est, même au milieu d'une phrase (nouvelle application).
- NVDA+alt+a : lire automatiquement les nouveaux messages, ou arrêter (nouvelle application).
- NVDA+alt+e : dire qui est en train d'écrire (nouvelle application).
- NVDA+alt+v : poser une ancre sur le salon ou le serveur où l'on est, ou la retirer ; NVDA+alt+d : liste des ancres ; NVDA+alt+q et NVDA+alt+w : ancre précédente et suivante (nouvelle application, expérimental, désactivé par défaut).
- Ctrl+Maj+M et Ctrl+Maj+D : touches de Discord pour le micro et le son ; NVDA dit ce qui a changé.
- Ctrl+6 : ouvrir le 6e serveur, sur les claviers où cette touche donne « - » (AZERTY).
- NVDA+alt+m : revenir à la dernière option du menu (ancienne application).
- NVDA+alt+r : enregistrer un rapport anonyme sur l'élément où l'on est.
- NVDA+alt+n : passer de la façon de l'extension à celle de Discord, et inversement, mode navigation activé ou désactivé (nouvelle application).

## Paramètres

Dans les paramètres de NVDA, la catégorie Discord App Access a douze options et deux boutons :

- Utiliser le mode navigation dans la nouvelle application Discord (activé par défaut). Désactivé, l'extension ne fait aucune page : on se sert de l'accessibilité propre à Discord (Tab, flèches, F6), et toutes les touches de Discord lui arrivent, comme Q, R ou E sur un message. NVDA+alt+n fait la même chose. L'ancienne application ne change pas.
- Focus à l'ouverture d'un salon (« Dans la zone de message » par défaut) : dans les deux applications. Dans un salon où l'on ne peut pas écrire, le premier choix lit le dernier message.
- Lire automatiquement les nouveaux messages du salon ouvert (désactivé par défaut) : NVDA dit l'auteur et le texte de chaque message qui arrive, pendant qu'on reste dans la zone de message. Dans un salon très actif, il parle souvent. NVDA+alt+a fait la même chose.
- Annoncer les nouveaux messages par (« Auteur et texte » par défaut) : l'auteur et le texte, l'auteur seul, ou seulement un son court.
- Nombre maximal de nouveaux messages lus d'un coup (5 par défaut, de 1 à 20) : s'il en arrive plus ensemble, NVDA dit combien, puis lit seulement les derniers.
- Longueur des nouveaux messages (« Message entier » par défaut) : NVDA arrête les longs messages après 100, 200, 500 ou 1000 caractères et dit que le message est coupé. NVDA+alt+i lit toujours le message entier.
- Heure des messages (« À la relecture » par défaut) : jamais dite, dite avec NVDA+alt+i et NVDA+alt+o, ou toujours dite, aussi quand un message arrive.
- Dire qui est en train d'écrire dans la conversation ouverte (activé par défaut), comme dans l'ancienne application.
- Langue du correcteur (« Automatique » par défaut, la langue de NVDA) : une des langues dont Windows a le dictionnaire.
- Utiliser les ancres sur les salons et les serveurs (expérimental, désactivé par défaut) : nouvelle application seulement. Une ancre marque un salon ou un serveur pour le retrouver vite. Dans la liste (NVDA+alt+d), Entrée ouvre l'ancre, même sur un autre serveur, et Suppr la retire. La liste est une arborescence : chaque serveur, avec ses salons dessous. NVDA+alt+q et NVDA+alt+w déplacent seulement le focus, entre les ancres du serveur ouvert. Un salon vocal n'est jamais rejoint : le focus va dessus, et c'est à toi d'appuyer sur Entrée. Les ancres sont enregistrées seulement sur ton ordinateur.
- Chercher automatiquement une mise à jour sur GitHub (absente quand l'extension vient de l'Add-on Store).
- Proposer aussi les préversions (désactivée par défaut ; absente quand l'extension vient de l'Add-on Store). Les préversions sont des versions d'essai publiées sur GitHub avant la version officielle. Elles sont moins testées et peuvent avoir plus de bugs que les versions stables.
- Chercher une mise à jour stable, et Chercher une préversion : deux boutons qui cherchent tout de suite sur GitHub (absents quand l'extension vient de l'Add-on Store).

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
- Au changement de salon, le focus va dans le champ pour écrire, plus sur la liste des membres, et le mode navigation reste actif : Entrée pour écrire.

## Mises à jour

À chaque démarrage de NVDA, puis toutes les 3 heures, l'extension cherche une nouvelle version sur GitHub et demande avant de l'installer : maintenant, demain, dans 3 jours ou dans 7 jours. Fermer la question la reporte d'une journée. Avec « Proposer aussi les préversions » coché, elle propose aussi les versions d'essai, et le dit dans sa question. Les préversions sont moins testées et peuvent avoir plus de bugs que les versions stables. Aucune recherche si elle a été installée par l'Add-on Store : c'est le Store qui la met à jour.

## Signaler un problème

Appuyer sur NVDA+alt+r sur l'élément où se trouve le problème. Le rapport est enregistré dans `%APPDATA%\nvda\discordAppAccess-reports`. Il est anonyme : les noms de personnes, de serveurs et de salons, les messages et les nombres sont remplacés par des codes neutres (m1, m2, 0) avant l'enregistrement. L'envoyer avec une description sur [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Questions, idées et avis sont les bienvenus dans les [discussions](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licence

GNU General Public License version 2. Auteur : Naxedim.

## Notes de version

La version la plus récente est en premier.

### 1.5.1

#### Nouveautés

- Nouvelle application : vous choisissez comment les nouveaux messages sont annoncés (auteur et texte, auteur seul, ou un son), combien sont lus d'un coup, et leur longueur maximale.
- Nouvelle application : vous choisissez quand l'heure des messages est dite.
- Nouvelle application : vous choisissez la langue du correcteur d'orthographe.
- Les deux applications : vous choisissez où va le focus à l'ouverture d'un salon (zone de message, dernier message, ou là où Discord le met).
- Nouvelle application, expérimental : des ancres sur les salons et les serveurs, pour les retrouver vite. À activer dans les paramètres.

#### Correctifs

- Nouvelle application : un mot mal écrit est remplacé plus vite après le choix de la correction.

### 1.5.0

#### Nouveautés

- Nouvelle application : NVDA peut lire les nouveaux messages du salon ouvert dès qu'ils arrivent. Désactivé par défaut ; NVDA+alt+a l'active ou le désactive.
- Nouvelle application : NVDA+alt+i et NVDA+alt+o relisent les derniers messages sans quitter la zone de message.
- Nouvelle application : NVDA dit qui est en train d'écrire, comme dans l'ancienne application ; NVDA+alt+e le dit à la demande.
- Ancienne application : NVDA+alt+n et NVDA+alt+p disent qu'elles sont pour la nouvelle application.

#### Correctifs

- Nouvelle application : après NVDA+alt+n, le mode navigation marche tout de suite.
- Nouvelle application : au changement de salon, le focus va dans le champ pour écrire sans vous être pris si vous faites déjà autre chose.
- Nouvelle application : quand Discord est figé, NVDA n'attend plus avec lui et dit que Discord ne répond pas.
- Nouvelle application : le texte que vous venez d'envoyer n'est plus relu.
- Nouvelle application : K, B et F mettent le curseur sur l'élément lui-même, plus juste avant.
- Nouvelle application : NVDA+F7 range les titres par niveau, et agit sur l'élément choisi même si la page a changé.
- Nouvelle application : la lecture continue ne fait plus défiler les messages pendant qu'elle les lit.
- Nouvelle application : le retour aux messages récents s'arrête dès que vous faites autre chose.
- Nouvelle application : en deux appuis, NVDA+alt+p ne lit que les détails de la voix.
- Nouvelle application : NVDA+alt+r écrit toujours un rapport, même quand la page ne peut pas être lue.
- Les deux applications : une mise à jour est vraiment cherchée toutes les 3 heures, et de nouveau après 5 minutes sans réseau.
- Les deux applications : quand une mise à jour est proposée, le focus est sur Demain, pour qu'une Entrée tapée à ce moment ne l'installe pas ; la question est redite quand vous revenez dans sa fenêtre.
- Les deux applications : une mise à jour déjà installée n'est plus reproposée avant la relance de NVDA.

### 1.4.2

#### Nouveautés

- Nouvelle application : lecture plus rapide ; un nouveau message ou une réaction ne fait relire que la partie de la fenêtre où il arrive.
- Nouvelle application : les champs de recherche (serveur, Ctrl+K, émojis) sont des zones d'édition ; la touche E y va.
- Nouvelle application : NVDA+alt+p dit le ping tout de suite ; deux appuis : aussi la moyenne et la perte de paquets.
- Nouvelle application : la touche D va à toutes les régions de Discord, et le salon ouvert est annoncé comme page courante.
- Nouvelle application : une option de menu qui en ouvre d'autres est annoncée comme un sous-menu.
- Ancienne application : au changement de salon, le focus va dans le champ pour écrire, plus sur la liste des membres.
- Ancienne application : au changement de salon, le mode navigation reste actif dans le champ pour écrire ; Entrée pour écrire.
- Ancienne application : NVDA+alt+n et le réglage du mode navigation ne la concernent plus ; elle garde toujours le mode navigation.
- Les deux applications : là où l'on ne peut pas écrire, le curseur va sur le dernier message et NVDA le lit.
- Les deux applications : deux boutons dans les paramètres, pour chercher une mise à jour stable ou une préversion.
- Les deux applications : une mise à jour est cherchée à chaque démarrage de NVDA et toutes les 3 heures ; la question peut être reportée de 1, 3 ou 7 jours, et la fermer la reporte d'une journée.
- Les deux applications : les rapports ne gardent rien des textes, pas même la longueur des mots.
- Ce guide a des notes de version.

#### Correctifs

- Nouvelle application : au changement de salon, le focus va plus sûrement dans le champ pour écrire.
- Nouvelle application : Ctrl+Fin dans la liste des messages va toujours au dernier message, et bien plus vite.
- Nouvelle application : plus aucun mot d'un message n'est perdu ni coupé.
- Nouvelle application : les messages de la boîte de réception sont lus avec leur heure, et le nom n'est plus lu deux fois.
- Nouvelle application : quand l'élément sous le curseur disparaît, le curseur reste près de sa place.
- Nouvelle application : la touche Applications ouvre le menu du bon élément même s'il est hors de l'écran, puis on revient à la même place.
- Nouvelle application : les activités, les tags de serveur et les cartes de lien sont lus en entier.

### 1.4.0

#### Nouveautés

- Les deux applications : NVDA+alt+n passe du mode navigation de l'extension à l'accessibilité propre à Discord, et inversement.
- Les deux applications : catégorie Discord App Access dans les paramètres de NVDA.
- Les deux applications : ce guide, dans les 30 langues de Discord.
- Les deux applications : les rapports sont anonymes.
- Nouvelle application : au changement de serveur ou de salon, le focus va dans le champ pour écrire.
- Nouvelle application : une fois remonté, un bouton après la liste des messages ramène aux messages récents ; Ctrl+Fin fait la même chose.
- Nouvelle application : virgule et Maj+virgule vont à la fin ou au début d'une liste ou d'un message.
- Nouvelle application : Ctrl+6 ouvre le 6e serveur sur les claviers où cette touche donne « - ».
- Nouvelle application : Entrée replie ou déplie une catégorie de salons et ouvre les boutons qui ont un menu.
- Nouvelle application : Échap ferme la boîte de réception, les paramètres et les autres fenêtres ; dans le champ pour écrire, il revient au mode navigation.
- Nouvelle application : les boutons qui n'apparaissent que sous la souris, comme « Y aller », sont accessibles.
- Nouvelle application : NVDA+alt+p dit le ping dans un salon vocal.
- Nouvelle application : si Discord se fige, NVDA le dit au lieu de se figer avec lui.

#### Correctifs

- Nouvelle application : plus de retard en écrivant dans le champ pour écrire.
- Nouvelle application : les messages de plusieurs lignes sont lus en entier, ligne par ligne.
- Nouvelle application : un message qui en suit un autre de la même personne dit son heure.
- Nouvelle application : le texte d'un message modifié n'est plus lu comme un titre.
- Nouvelle application : les anciens messages et les longues listes (amis, membres) se chargent en entier au fil de la lecture.
- Nouvelle application : les messages privés non lus en haut de la liste des serveurs sont un par ligne, et chacun peut être ouvert.
- Nouvelle application : Entrée ne peut plus envoyer un brouillon par erreur.
- Nouvelle application : après l'envoi d'un message, son dernier mot n'est plus collé au premier mot du suivant.
- Nouvelle application : la durée d'appel ne coupe plus la parole.
- Nouvelle application : dans les paramètres, le bouton radio choisi est annoncé coché et les valeurs sont lues une seule fois.

### 1.3.1

#### Nouveautés

- Les deux applications : NVDA+alt+f énumère les fautes d'orthographe du champ pour écrire.
- Nouvelle application : les mots mal écrits font jouer un son pendant la frappe, et la touche Applications propose des corrections.
- Nouvelle application : les anciens messages se chargent quand on arrive en haut d'un salon.

#### Correctifs

- Nouvelle application : dans le champ pour écrire, la touche Applications ouvre le menu du mot sous le curseur.
- Nouvelle application : le texte du champ pour écrire n'est lu qu'une fois.

### 1.3.0

#### Nouveautés

- La nouvelle application Discord (Phoenix) est prise en charge : mode navigation comme sur une page web, avec les touches de navigation rapide, les titres et les régions, sur une page qui suit Discord toute seule.
- Nouvelle application : Entrée sur un serveur ou un message privé l'ouvre.
- Nouvelle application : le micro et le son sont des interrupteurs ; Ctrl+Maj+M et Ctrl+Maj+D disent ce qui a changé.
- Nouvelle application : la touche Applications ouvre le menu de l'élément où l'on est.

### 1.2.1

#### Correctifs

- La question de mise à jour ne fige plus NVDA, et elle est lue avant ses boutons.

### 1.2.0

#### Correctifs

- L'extension fonctionne avec l'extension Discord Message Hotkeys.

### 1.1.0

#### Nouveautés

- L'extension cherche une mise à jour une fois par jour ; on peut l'installer tout de suite, ou revoir la question le lendemain ou dans 7 jours.

### 1.0.0

Première version publique, pour l'ancienne application.

#### Nouveautés

- Les menus contextuels sont lus en entier ; sur le volume d'un utilisateur, haut et bas changent d'option.
- La liste des serveurs passe d'elle-même en mode formulaire.
- Les boutons caméra, partage d'écran et activité disent ce qu'ils font.
- L'extension parle les 30 langues de Discord et cherche les mises à jour sur GitHub.
