# Annonce de Discord App Access 1.3.0 (à copier-coller)

Deux versions : une longue pour les listes de diffusion et les forums, une courte pour Mastodon, Reddit ou un salon
Discord. Anglais d'abord, français ensuite.

---

## English, long (mailing lists, forums)

Subject: Discord App Access 1.3.0: the new Discord app (Phoenix) is now usable with NVDA

Hello everyone,

Discord is moving to a new desktop app, rewritten in Rust and called Phoenix (early access, in Discord's
Settings > Phoenix). With NVDA, this new app is almost unusable: it gives NVDA no browse mode at all.

Discord App Access 1.3.0 fixes that. It builds a browse mode for the new app, modelled on Discord in a web
browser, and it keeps everything it already did for the older app. You do not have to choose: the same add-on
works with both apps.

In the new app:
- Browse mode as on a web page: the arrows read the window, quick navigation keys work (H for each message,
  D for regions, B, K, E, F, I...), NVDA+F7 lists the elements, Enter activates, Shift with the arrows selects
  text.
- The page follows Discord without delay, when you switch channels and when new messages arrive.
- Enter on a server or a direct message opens it at once.
- The inbox, settings, Soundboard and screen share are dialogs with clear headings.
- Microphone and sound are switches (X key); Ctrl+Shift+M and Ctrl+Shift+D say what changed.
- The Applications key opens the menu of the element you are on, and the arrows no longer get stuck in menus.

In the older app: context menus read in full, user volume with the arrows, named camera and screen share
buttons, and a server list that is easy to browse.

The add-on works in every Discord language, alongside Discord Message Hotkeys, and checks for updates once a
day (it always asks before installing).

Download: https://github.com/Naxedim/DiscordAppAccess/releases/latest
It has also been submitted to the NVDA Add-on Store.

Feedback is welcome: NVDA+alt+r writes a report about the current element, which helps a lot to fix a
problem. Reports are anonymous: names of people, servers and channels, messages and numbers are replaced by
neutral codes before the file is saved.

Naxedim

---

## English, short (Mastodon, Reddit, Discord)

Discord's new desktop app (Phoenix, written in Rust) has no browse mode with NVDA. Discord App Access 1.3.0
adds one, modelled on Discord in a browser: headings, regions, messages, quick navigation keys, NVDA+F7, text
selection, menus. The older app still works too. Free and open source:
https://github.com/Naxedim/DiscordAppAccess/releases/latest
#NVDA #Discord #Accessibility #Blind

---

## Français, longue (listes de diffusion, forums)

Objet : Discord App Access 1.3.0 : la nouvelle application Discord (Phoenix) utilisable avec NVDA

Bonjour à tous,

Discord passe à une nouvelle application pour ordinateur, réécrite en Rust et appelée Phoenix (accès anticipé,
dans Paramètres > Phoenix). Avec NVDA, cette nouvelle application est presque inutilisable : elle ne donne
aucun mode navigation à NVDA.

Discord App Access 1.3.0 corrige cela. L'extension construit un mode navigation pour la nouvelle application,
sur le modèle de Discord dans un navigateur web, et garde tout ce qu'elle faisait déjà pour l'ancienne. Pas
besoin de choisir : la même extension marche avec les deux applications.

Dans la nouvelle application :
- Mode navigation comme sur une page web : les flèches lisent la fenêtre, les touches de navigation rapide
  marchent (H pour chaque message, D pour les régions, B, K, E, F, I...), NVDA+F7 liste les éléments, Entrée
  active, Maj avec les flèches sélectionne du texte.
- La page suit Discord sans attendre, au changement de salon et à l'arrivée de nouveaux messages.
- Entrée sur un serveur ou un message privé l'ouvre tout de suite.
- La boîte de réception, les paramètres, la Soundboard et le partage d'écran sont des boîtes de dialogue avec
  des titres clairs.
- Micro et son sont des interrupteurs (touche X) ; Ctrl+Maj+M et Ctrl+Maj+D disent ce qui a changé.
- La touche Applications ouvre le menu de l'élément où l'on se trouve, et les flèches ne restent plus bloquées
  dans les menus.

Dans l'ancienne application : menus contextuels lus en entier, volume d'un utilisateur aux flèches, boutons
caméra et partage d'écran nommés, liste des serveurs facile à parcourir.

L'extension marche dans toutes les langues de Discord, avec Discord Message Hotkeys, et cherche une mise à jour
à chaque démarrage de NVDA et toutes les 3 heures (elle demande toujours avant d'installer).

Téléchargement : https://github.com/Naxedim/DiscordAppAccess/releases/latest
Elle a aussi été proposée à l'Add-on Store de NVDA.

Vos retours sont les bienvenus : NVDA+alt+r écrit un rapport sur l'élément en cours, très utile pour corriger
un problème. Les rapports sont anonymes : les noms de personnes, de serveurs et de salons, les messages et les
nombres sont remplacés par des codes neutres avant l'enregistrement.

Naxedim

---

## Français, courte (Mastodon, Reddit, Discord)

La nouvelle application Discord pour ordinateur (Phoenix, écrite en Rust) n'a aucun mode navigation avec NVDA.
Discord App Access 1.3.0 en ajoute un, comme Discord dans un navigateur : titres, régions, messages, touches de
navigation rapide, NVDA+F7, sélection de texte, menus. L'ancienne application marche toujours. Gratuit et libre :
https://github.com/Naxedim/DiscordAppAccess/releases/latest
#NVDA #Discord #Accessibilité #Aveugle
