# Extension NVDA pour Discord (discordAccess)

Demande du joueur (2026-12-12) : depuis peu, la touche Applications sur une personne dans un serveur ne lit plus
toutes les informations, peut-être ailleurs aussi. Discord mis à jour le 10 décembre (app-1.0.9273), NVDA 2026.3.2.

- Sources : `extension/appModules/discord.py`. Essais : `python test_discord.py`.
- Construire : `python "D:\MOD access\boite a outils\nvda\construire_extension.py" extension --sortie discordAccess-VERSION.nvda-addon`
- Rapports écrits par NVDA+alt+r : `%APPDATA%\nvda\discordAccess-rapports` (noms de personnes : ne rien en committer).
- La version 0.1.0 complète les menus sans que la cause soit confirmée : lire un rapport avant de corriger davantage.
- 2026-12-12 : blocages dans les menus à sous-menus et le choix du statut, déjà sans l'extension. La 0.2.0 force
  le mode formulaire dans les menus (hypothèse non confirmée).
- Le joueur installe et relance NVDA lui-même.
