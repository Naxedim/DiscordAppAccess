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

- **Store, 15/12 : relecteur josephsl (addon-datastore#13834 et discussion #13836).** Quatre versions envoyées en
  deux jours gênent la relecture : plus AUCUN envoi au Store avant le 22/12 au moins, sinon toutes les demandes
  risquent d'être rejetées. Ensuite, regrouper les corrections et n'envoyer qu'une version de temps en temps. Les
  essais se demandent sur la liste de diffusion des extensions NVDA, pas par le Store. GitHub peut continuer
  (préversions), sans formulaire du Store.

## 1.3.0 : les deux extensions réunies (demande du joueur, 14/12)
- Discord Phoenix Access (`D:\MOD access\discord phoenix NVDA`, jamais publiée) est réunie ici : une seule
  extension, une seule mise à jour automatique. Son historique (versions 0.1.0 à 1.0.3, ce qui a été vérifié dans
  Phoenix) reste dans le CLAUDE.md de ce dossier-là, à lire avant de toucher à la partie Phoenix.
- **Aucun pseudo, aucun nom de serveur, aucun nom de salon** dans le code, les commentaires ou les essais
  (dépôt public ; règle du joueur). Essais : mots neutres (Auteur, Personne, Serveur, salon-1).
- Fichiers (`extension/appModules/`) :
  - `discord.py` : aiguillage. `class AppModule(ancien.PartieAncienne, phoenix.PartiePhoenix, autre)` ; le
    rapport NVDA+alt+r (texte de la partie de l'application du focus). Hérite de Discord Message Hotkeys, jamais
    de l'ancienne extension `discordPhoenixAccess` si elle est encore installée (elle ferait tout en double).
  - `_discordPhoenix.py`, `_discordPhoenixPage.py`, `_discordPhoenixDocument.py` : nouvelle application,
    seulement les fenêtres `Zed::Window`.
  - `_discordAncien.py` : ancienne application.
  - `_discordCommun.py` : trace (`discordAppAccess-reports/trace.txt`), dossier des rapports, `estPhoenix`.
- Comportement gardé tel que le joueur l'a essayé avec les deux extensions : la partie ancienne passe
  d'abord et agit sur TOUS les éléments, y compris ceux de Phoenix (mode formulaire forcé sur les menus, noms
  d'options complétés, flèches haut/bas du volume, retour dans le menu).
- NVDA+alt+p (rapport Phoenix) n'existe plus : NVDA+alt+r fait le rapport dans les deux applications.
- Essais : `python test_discord.py` (ancienne application, ordre des modules, rapport) et
  `python test_phoenix.py` (nouvelle). Outils Phoenix : `page_phoenix.py`, `arbre_phoenix.ps1`,
  `piloter_phoenix.ps1` (voir le CLAUDE.md de l'ancien dossier Phoenix). Leurs sorties ont des noms : jamais
  committées.
- Chez le joueur : désinstaller l'extension Discord Phoenix Access une fois la 1.3.0 installée.

## Retirer l'ancien Discord (quand tout le monde sera passé à la nouvelle application)
1. Supprimer `extension/appModules/_discordAncien.py` ; dans `discord.py`, retirer `ancien = …`,
   `ancien.PartieAncienne` des bases d'`AppModule` et la branche `ancien` du rapport.
2. Avant, vérifier dans Phoenix (avec le joueur) ce que la partie ancienne y faisait aussi : menus en mode
   formulaire, noms d'options, volume (haut/bas), retour dans le menu. Ce qui sert encore passe dans
   `_discordPhoenix.py`.
3. Essais : retirer de `test_discord.py` ceux de l'ancienne application (garder ordre des modules, rapport,
   mise à jour).
4. `traductions.py` : retirer les phrases « Menu, press the arrow again », « {name}, submenu »,
   « Discord: return to the last menu option », « No menu to return to » (et leurs traductions), retirer les
   lignes « Older app » des descriptions et `NVDA+alt+m` des repères vérifiés ; README : section « Older app ».
- 1.3.0 officielle le 14/12 (demande du joueur), publiée directement sans préversion, avec la correction
  « Entrée sur un serveur ou un MP » (Phoenix n'offre que SelectionItem sur ces TreeItem : focus puis Entrée
  envoyée, pas de mode formulaire pendant 1,5 s). Store : demande 1.3.0 = addon-datastore#13831 (attend
  l'approbation manuelle du premier envoi) ; message posté sur #13787 (1.2.1) disant que la 1.3.0 la remplace.
- 1.3.1 (à essayer, pas publiée) : anciens messages dans Phoenix (journal du 14/12 : liste de 13 messages, flèche
  haut en haut de liste ne charge rien). Phoenix n'a aucun motif de défilement UIA sur la liste ; il charge les
  anciens messages en défilant. Curseur sur le premier message de la liste (ou avant, dans la liste) : 5 crans de
  molette vers le haut au milieu de la liste, au plus une fois par seconde, souris remise à sa place après 150 ms
  (`listeEnHaut` dans la page, `_curseurPose` dans le document). Les messages chargés arrivent à la relecture.
- Journal du 14/12 à 22 h 30 : le chargement marche (liste 57 → 79 messages), mais il a fallu ~8 s et plusieurs
  allers-retours : 5 crans n'amenaient pas la liste tout en haut, où seulement Phoenix charge. Maintenant 20 crans,
  et le chargement part dès l'un des 3 premiers messages (`MESSAGES_EN_HAUT`), comme Discord dans Chrome.
- Retour aux messages récents (joueur, 14/12 : « avant il y avait un bouton ») : aucun bouton dans l'arbre de
  Phoenix (vu de l'extérieur). Après être remonté, Phoenix a retiré les récents ; sur l'un des 3 derniers
  messages, molette vers le bas (`listeEnBas`), seulement si l'on est remonté dans ce salon (`_remonte`, remis à
  faux au changement de salon). Journal (niveau info) : « liste des messages (N), défilement vers le haut/bas »
  et « messages chargés, N -> M, X s après le défilement ».
- Essai du joueur (14/12, soir) : anciens messages et retour aux récents dans Phoenix, « cela fonctionne ».
- Correcteur dans la zone d'écriture (joueur, 14/12) : la touche Applications faisait le clic droit au milieu de
  la zone, pas sur le mot. Maintenant au milieu du caractère du curseur d'écriture (celui d'avant en fin de mot),
  `positionDuCurseurDEcriture`. Fautes non annoncées par NVDA : la zone (UIA, TextPattern) a été lue vide de
  l'extérieur, impossible de voir si Phoenix signale les fautes (annotations) ; l'ancien client Chromium le
  faisait. À vérifier avec un mot fautif tapé par le joueur (rapport NVDA+alt+r dans la zone).
- Correcteur d'orthographe (joueur, 14/12) : Phoenix ne donne AUCUN attribut de texte à sa zone d'écriture (lu de
  l'extérieur avec une phrase fautive : soulignement, couleur, police « non pris en charge »), donc NVDA ne peut
  pas voir les fautes. L'extension utilise le correcteur de Windows (ISpellCheckerFactory en ctypes pur,
  `_discordPhoenixCorrecteur.py`), celui d'Edge et Chrome sous Windows, langue de NVDA puis de Windows (demande du
  joueur). Phoenix seulement pour le son à la frappe (`event_typedCharacter`, son `textError.wav` de NVDA) et le
  menu de la touche Applications sur un mot faux (menu wx de NVDA : propositions, Ignorer, Ajouter au
  dictionnaire, Menu de Discord ; remplacement par touches injectées : droite, retour arrière, caractères
  Unicode). NVDA+alt+f énumère les fautes dans les deux applications. Ancien Discord : rien d'autre ne change.
- Zone « Modifier le message » : journal complet du 14/12, c'est bien une zone d'édition, Entrée y passe en mode
  formulaire. Son texte était lu deux fois (valeur dans le champ ET dans la page) : corrigé. Pas encore vu si le
  mode formulaire arrive seul à l'ouverture de « Modifier ».
- Essai du joueur (14/12, 23 h) : son à la fin d'un mot faux OK. Touche Applications sur la faute : NVDA figé
  9,5 s (watchdog, pile dans `GetPopupMenuSelectionFromUser` appelé depuis le script) : un menu modal ouvert
  pendant un script bloque le cœur de NVDA ; ouvert maintenant par `wx.CallAfter`. Relecture sans les fautes :
  la zone d'écriture de Phoenix a une classe de recouvrement (`ZoneDEcriturePhoenix`) dont le TextInfo marque les
  mots faux (« invalid-spelling » dans getTextWithFields, comme Chrome) ; NVDA les dit selon son réglage
  « fautes d'orthographe » (son ou parole). Seulement en mode formulaire (le mode navigation lit la page).
- Remplacement d'un mot (joueur, 14/12) : le mot était effacé et rien n'était écrit. Essai de l'assistant dans
  la zone vide du joueur : les lettres Unicode injectées passent, mais envoyées dans la même rafale que les
  flèches et retours arrière, Phoenix les perd ; 30 ms entre les deux suffisent (`DELAI_LETTRES` = 60 ms).
  ValuePattern.SetValue est accepté par Phoenix mais ne change rien : inutilisable.
- Essai du joueur (14/12, soir) : correcteur dans Phoenix (son à la frappe, fautes à la relecture, menu des
  corrections et remplacement du mot), « cela fonctionne ».
- 1.3.1 officielle le 14/12 (demande du joueur) : correcteur, anciens messages, zone d'écriture lue une fois.
  GitHub latest = v1.3.1 ; Store : demande 1.3.1 = addon-datastore#13834 (envoyée par le joueur, attend comme #13831 l'approbation manuelle).
- 1.3.2 (à essayer, pas publiée) : messages de plusieurs lignes (joueur, 14/12) : Phoenix met maintenant tout le
  texte, retours à la ligne compris, dans un seul texte (« \nligne 1\nligne 2\n » entre la mention et le lien) ;
  `Noeud.nom` étant nettoyé, tout tenait sur une ligne. `Noeud.brut` garde le nom donné par Phoenix, `_texte` fait
  une ligne de page par ligne du message.
- Lignes après un lien (joueur, 14/12) : dans l'arbre, Phoenix arrête le texte du message au lien ; la suite n'est
  que dans le nom de l'article. `suiteDuMessage` cherche dans l'ordre les textes du message (sans l'en-tête) dans
  le nom, prend ce qui suit le dernier trouvé, coupe au texte d'un élément suivant (aperçu de lien) et retire la
  date et l'heure finales (`HEURE_EN_FIN`). Comparé sur trois arbres relevés : seules les lignes manquantes
  s'ajoutent. Pas fait si un groupe en ligne écrit déjà la suite de son nom (ancienne forme, `resteDuNom`).
- Latence en écrivant (joueur, 15/12) : NVDA appelle `getAlternativeScript` du document sur le fil du clavier,
  avant de laisser passer la touche, même en mode formulaire. La relecture de la page faite là (si elle avait plus
  de 0,3 s) retardait chaque lettre dans Discord. En mode formulaire, plus rien n'y est fait. Journal : la parole
  des lettres restait rapide (médiane 21 ms), le retard était dans Discord.
- Essai du joueur (15/12) : latence en écrivant, « c'est mieux ».
- Heure des messages suivis (joueur, 15/12 : visible et lue par NVDA dans Chrome) : un message qui suit un autre
  de la même personne n'a pas d'en-tête ; son heure n'est que dans le nom de l'article (« …, 23:39 »).
  `heureDuNom` la prend (sans la date, déjà dans les séparations des jours) et l'écrit en première ligne de
  l'article (texte simple, pas un titre).
- Ctrl+6 (joueur, 15/12, « Ctrl+- » en AZERTY) : Phoenix ne change pas de serveur sur cette touche (essai de
  l'assistant, touche injectée sans NVDA : Ctrl+5 et Ctrl+7 marchent, Ctrl+6 rien, pas de zoom non plus). Dans
  Phoenix, si la touche 6 donne « - » (`caractereDeLaTouche`, MapVirtualKeyW), l'extension ouvre le 6e élément du
  premier niveau de la liste des serveurs (`serveurs(page)`, focus puis Entrée comme l'Entrée sur un serveur).
  Sinon et dans l'ancien Discord, la touche passe telle quelle.
- Ctrl+6, suite (joueur : « toujours pas ») : focus + Entrée envoyée pendant que Ctrl est encore tenu = Ctrl+Entrée.
  Le serveur est maintenant ouvert par la sélection UIA (`UIASelectionItemPattern.Select()`), vérifiée de
  l'extérieur : Phoenix ouvre le serveur sélectionné. Journal (info) : « Ctrl+6, ouverture du 6e élément » ou
  « Ctrl+6 laissé à Discord ».
- Ctrl+6, suite 2 : journal du 15/12, 0 h 22 : après un rechargement, « document False » (page du mode navigation
  pas trouvée), puis trois Ctrl+6 sans trace. `ouvrirServeur` lit maintenant la liste directement dans la fenêtre
  (UIA : Tree puis ses TreeItem enfants, SelectionItem.Select), sans la page ; chaque arrêt est écrit au journal.
- Ctrl+6, suite 3 : journal « liste des serveurs trop courte (3) » : la liste n'a que 3 ou 4 enfants directs
  (groupes). Les serveurs = tous ses TreeItem descendants sans TreeItem parent avant la liste (vérifié de
  l'extérieur : 35, le 6e = le bon serveur).
- Essai du joueur (15/12) : Ctrl+6 ouvre le 6e serveur, « fonctionne ».
- Échap (joueur, 15/12 : boîte de réception, paramètres) : en mode navigation NVDA envoie Échap, mais le focus
  système est resté ailleurs (liste des serveurs) et Phoenix ne ferme une boîte que si le focus y est.
  `script_echap` du document : focus sur l'élément du curseur s'il est dans la boîte (sinon le premier
  focalisable de la boîte, `ficheAFocaliserPourEchap`), puis Échap après 100 ms. Mode formulaire : comme NVDA.
  Échap est dans `__gestures` du document (une seule table par classe : la seconde écrase la première).
- Liste des membres (joueur, 15/12, journal) : en mode navigation, le focus système resté sur un serveur, Phoenix
  déplace ce focus au serveur voisin environ 0,8 s après une flèche lue par NVDA ailleurs (haut → serveur
  précédent, bas → suivant) ; NVDA y emmenait le curseur. Cause dans Phoenix non trouvée (aucune touche renvoyée
  par l'extension, aucun défilement). `event_gainFocus` du document ignore un focus sur un serveur arrivé moins
  de 1,5 s après une touche lue par NVDA, curseur hors de la liste des serveurs (journal : « focus déplacé par
  Discord dans la liste des serveurs, ignoré »).
- MP non lus en haut de la liste des serveurs (joueur, 15/12) : Phoenix donne un TreeItem par personne dans un
  Group « Messages privés », la page les mettait sur une ligne (`_enLigne`) et Entrée n'ouvrait que le premier.
  Un groupe qui contient des TreeItem n'est plus mis sur une ligne (essai `test_mp_non_lus_un_par_ligne`).
- Comparaison complète ancien / Phoenix par NVDA (15/12) : `rapports/comparaison-ancien-phoenix-2026-12-15.md`
  (noms dedans, jamais committé). Liste des corrections proposées au joueur dans ce rapport.
- Corrections issues de la comparaison (15/12, 1.3.2, à essayer par le joueur ; vérifiées sur arbres relevés
  et essais, pas encore dans NVDA) : listes d'amis/MP/membres chargées par molette au bord (`bordDeListe`) ;
  touche Applications : élément d'une liste rendu visible avant le clic droit (`_clicDroitVisible`, une liste de
  Phoenix a la taille de sa partie visible) ; Échap dans la zone d'écriture = mode navigation ; nom, pseudo,
  statut sous « Gérer le profil » ; fenêtres internes = DIALOG (`FenetreDePhoenix`) ; profil : titres 2,
  badges un par ligne ; panneau du bas jamais « main » ; caméra/partage = boutons bascule.
  Suite, après relevés pilotés par l'assistant (15/12, joueur d'accord) : Entrée en mode navigation sur un
  bouton à menu = focus + Entrée (doAction échoue, le clic de NVDA ne gardait pas « Ton statut » ouvert) ;
  « Ton statut »/« Orbs » plus en titres (règle des catégories hors fenêtres) ; plus de « ) » ni de boutons
  du même nom répétés ; Ctrl+K : positions déjà dites, lettres dites par l'extension (liste déroulante, pas
  une zone d'édition pour NVDA) ; radio choisi = CHECKED ; valeurs plus dans le champ ; menu ouvert = focus
  sur sa 1re option (Phoenix suit le focus UIA) ; durée d'appel : nameChange du focus où seuls les nombres
  changent ignoré (toutes les 15 s). Phoenix ne marque aucun thème choisi dans Apparence sauf
  « Synchroniser » : rien à lire de plus. Reste (à vérifier d'abord) : tag de serveur.
- Catégories de salons (joueur, 15/12) : Entrée en mode navigation les replie/déplie par le motif UIA
  ExpandCollapse (`replierOuDeplier`, bouton réduit/développé dans un élément de liste, hors fenêtre).
- Ping (joueur, 15/12) : Phoenix ne le montre que dans la fenêtre « Détails de la voix ». NVDA+alt+p
  (`lirePing`) l'ouvre par Invoke, lit les lignes chiffrées, la referme par Invoke ; pas en vocal = message.
  Lignes lues par FindAll (le parcours enfant par enfant ne rendait rien dans NVDA). Entrée qui ouvre une
  fenêtre : focus UIA sur son premier élément, puis gainFocus donné à NVDA (Phoenix ne le signale pas). Bouton
  double « Détails de la voix » fusionné. Essai du joueur (15/12) : ping, Entrée sur Détails de la voix et
  bouton unique, « cela fonctionne ».
  Essais de l'assistant : ne pas ramener Phoenix au premier plan pendant que le joueur tape (une lettre est
  partie dans la zone de message le 15/12) ; préférer les motifs UIA, qui n'envoient aucune touche.
- Installer chaque version construite : `boite a outils\nvda\installer_extension.py FICHIER` ; le joueur
  relance NVDA. Ne pas piloter Phoenix pendant que le joueur l'utilise (dernière touche dans nvda.log).
- Échap après NVDA+espace (mode formulaire manuel) : NVDA ne repasse pas en navigation, il envoie Échap à
  Discord (règle de NVDA, `disableAutoPassThrough`) ; si le focus est hors de la boîte ouverte, l'extension l'y
  met d'abord.
- Paramètres du serveur (comparaison des 18 onglets ancien / Phoenix, 15/12, relevés UIA sans toucher aux
  réglages) : presque tout se lit pareil. Corrigé : paragraphe dont les liens sont les enfants (texte perdu),
  lien répété en fin de texte, titres marqués seulement par la classe `mana-heading-named-by-text` (titres 2),
  phrase découpée en un texte par mot (« Activer la communauté »). Pas faisable : Phoenix ne donne pas
  « 0/2 boosts » (Autocollants) ni les dates exactes et « Invité(e) par » des membres (pas de vrai tableau).
  Phoenix a planté trois fois (heap corruption, journal `phoenix/logs/discord-desktop.log`) pendant un relevé
  UIA complet juste après un changement d'onglet ; jamais avec NVDA seul : attendre 4 s ou plus avant un relevé.
- 1.3.2 en préversion GitHub le 15/12 (branche `essais`, demande du joueur), pas envoyée au Store (pause). Le
  joueur l'annoncera lui-même sur la liste nvda-addons@groups.io (message d'annonce à rédiger s'il le demande).
