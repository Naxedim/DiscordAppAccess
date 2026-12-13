# Extension NVDA pour Discord (discordAppAccess, « Discord App Access »)

Demande du joueur (2026-12-12) : depuis peu, la touche Applications sur une personne dans un serveur ne lit plus
toutes les informations, peut-être ailleurs aussi. Discord mis à jour le 10 décembre (app-1.0.9273), NVDA 2026.3.2.

- Sources : `extension/appModules/discord.py`. Essais : `python test_discord.py`.
- Construire : `python "D:\MOD access\boite a outils\nvda\construire_extension.py" extension --sortie discordAppAccess-VERSION.nvda-addon`
- Rapports écrits par NVDA+alt+r : `%APPDATA%\nvda\discordAppAccess-reports` (avant 1.0 : `discordAccess-rapports`) (noms de personnes : ne rien en committer).
- La version 0.1.0 complète les menus sans que la cause soit confirmée : lire un rapport avant de corriger davantage.
- 2026-12-12 : blocages dans les menus à sous-menus et le choix du statut, déjà sans l'extension. La 0.2.0 force
  le mode formulaire dans les menus (hypothèse non confirmée).
- 2026-12-12, journal entrées/sorties : cause vue. Le focus tombe sur le document (« ￼ », flèches muettes) après
  le volume utilisateur (flèche bas) ou après le sous-menu Applications (champ de recherche). La 0.3.0 redonne
  le focus à la dernière option (aussi NVDA+alt+m). À confirmer par le joueur.
- 0.4.0 : haut et bas sur le volume changent d'option (gauche et droite règlent), règle voulue par le joueur.
  Trace automatique : `discordAppAccess-reports/trace.txt`, à lire en premier en cas de blocage.
- 0.4.2 : sur « Rôles » (et autres sous-menus) Discord met le focus sur un menu sans nom, NVDA coupait le nom.
- 0.5.0 confirmée par le joueur (« cela ne bug plus ») : depuis le volume, rendre le focus au menu puis envoyer la
  flèche à Discord ; ne jamais déplacer soi-même le focus d'une option à l'autre (Discord ne suit pas).
- Le joueur installe et relance NVDA lui-même.
- 0.6.0 (à confirmer) : les boutons caméra, partage d'écran et activité n'ont aucun nom ; la phrase est dans un
  groupe frère de classe `hiddenVisually`. Elle est écrite dans le bouton (focus et mode navigation).
  L'arbre de Discord se lit de l'extérieur avec UIAutomation (PowerShell), sans rien demander au joueur.
- 0.7.0 (à confirmer) : liste des serveurs = arborescence, avec sous chaque serveur une infobulle cachée qui
  multiplie les lignes. Mode formulaire automatique au focus et quand le curseur y arrive (demande du joueur).
- 1.0.0 (2026-12-13) : renommée discordAppAccess, dépôt public https://github.com/Naxedim/DiscordAppAccess,
  auteur Naxedim <naxedim@hotmail.com> (choix du joueur), licence GPL v2.
  Phrases en anglais dans le code (règle NVDA), traduites dans les 29 autres langues de Discord par
  `traductions.py` (vérifier avec `--verifier`). Rien ne dépend des textes de Discord : rôles et classes seulement.
- Mises à jour : `globalPlugins/discordAppAccessUpdate.py` lit la dernière publication GitHub, demande, télécharge
  et ouvre le .nvda-addon (NVDA demande confirmation). Pas de recherche si installée par le Store (addons/NOM.json).
- Publier une version : monter `version` du manifeste, construire, `gh release create vX.Y.Z FICHIER.nvda-addon`.
- 1.1.0 : recherche une fois par jour (réveil chaque heure, `lastCheck`) ; boîte à trois boutons traduits :
  Installer maintenant, Demain (Échap, redemande le lendemain), dans 7 jours (`postponedUntil`).
  Boutons dans `BOUTONS` de `traductions.py`, une lettre de raccourci distincte par bouton (vérifiée).
- À chaque nouvelle version (après la release GitHub) : `python "D:\MOD access\boite a outils\nvda\formulaire_store.py" Naxedim/DiscordAppAccess --nom "Discord App Access"`
  ouvre le formulaire de l'Add-on Store prérempli ; le joueur le valide (bouton Create). Une demande créée par
  l'API serait ignorée : le robot de NV Access attend le label posé par le formulaire web.
- 1.2.0 : cohabitation avec Discord Message Hotkeys (même `appModules/discord.py`). NVDA ne prend que le module du
  premier dossier de `appModules.__path__` (insert(0) par extension, dossiers par ordre alphabétique : le dernier
  gagne). Le globalPlugin met notre dossier devant, et notre AppModule hérite de celui de l'autre extension.
  Description du manifeste : `DESCRIPTIONS` de `traductions.py`, une par langue, même nombre de points
  que l'anglaise (vérifié) ; elle doit dire exactement ce que fait l'extension.
- 2026-12-13, 1.1.0 chez le joueur : NVDA figé 15 s, muet, 20 s après le démarrage (watchdog « freeze » dans
  nvda-old.log), à l'ouverture de la boîte de mise à jour. Cause retenue : wx.MessageDialog avec boutons renommés =
  TaskDialog native, sa boucle ne traite pas les wx.CallAfter dont dépend le cœur de NVDA. La 1.0.0 (Oui/Non
  simple) avait marché. 1.2.1 : fenêtre wx.Dialog non modale à nous (essai : aucune boîte native dans le code),
  état dans `discordAppAccess-update.json` (nvda.ini n'est écrit qu'à la sortie), étapes en log.info.
- 1.2.1 officielle le 13/12 après essai du joueur (GitHub latest). Store : demande 1.2.1 =
  addon-datastore#13787 ; message posté sur #13782 (1.2.0) disant que la 1.2.1 la remplace.
- Boîte de mise à jour : `gui.message.MessageDialog` de NVDA (2025.1+), montrée avec Show(), boutons CUSTOM_1..3 ;
  la fenêtre faite main ne sert que si elle manque. Avec la fenêtre faite main, NVDA lisait le titre puis le
  bouton, sans le texte (joueur, 13/12).
- Essais avant publication : préversion GitHub (`gh release create vX.Y.Z --prerelease --target essais`), code
  poussé sur la branche `essais`, master reste sur la dernière version officielle. `releases/latest` ignore les
  préversions : ni la mise à jour automatique ni le Store ne les voient. Passer en officielle une fois validée
  (`gh release edit vX.Y.Z --prerelease=false --latest`, puis fusionner `essais` dans master).
- Essayer la boîte sans rien publier : copie de l'extension numérotée 1.0.9 (`discordAppAccess-essai-boite.nvda-addon`)
  et `discordAppAccess-update.json` remis à `{"lastCheck": 0, "postponedUntil": 0}`, NVDA redémarré après.
- Préversion non publiée officiellement : le joueur veut la remplacer sous le même numéro (supprimer la
  publication GitHub et son tag, puis recréer), pas monter le numéro. 1.2.2 créée puis fondue dans la 1.2.1.
- 1.2.1 (préversion) : NVDA lisait le titre et le bouton de la boîte, jamais son texte. Le globalPlugin dit la
  question dans event_gainFocus quand le focus entre dans la boîte (avant le bouton), une fois ; annonce de secours
  après 1,5 s si le focus n'y entre pas. Recherche 5 s après le démarrage (20 s trop long pour le joueur).
