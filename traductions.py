# -*- coding: utf-8 -*-
"""Écrit les traductions de l'extension (locale/LANGUE/LC_MESSAGES/nvda.po et locale/LANGUE/manifest.ini).

Les langues sont celles de l'application Discord. Les phrases anglaises sont la source (règle de NVDA).
Usage : python traductions.py          écrit les fichiers
        python traductions.py --verifier   vérifie que chaque phrase de l'extension est traduite partout
"""

import ast
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
LOCALE = os.path.join(ICI, "addon", "locale")

PHRASES = [
	"Menu, press the arrow again",
	"{name}, submenu",
	"Discord: return to the last menu option",
	"No menu to return to",
	"Discord: write a report about the current element and menu",
	"Discord report failed",
	"Discord report saved",
	"Discord App Access is up to date ({version})",
	"Discord App Access: could not check for updates",
	"Discord App Access version {new} is available (installed: {old}).\nDownload and install it now?",
	"Discord App Access update",
	"Downloading Discord App Access {version}",
	"Discord App Access: download failed",
	"Discord App Access: check for updates on GitHub",
	"Checking for updates",
	"{name}, on",
	"{name}, off",
	"Refreshed",
	"Discord: list the spelling errors of the message field",
	"Not in a text field",
	"Windows spell checker unavailable",
	"Spelling errors: {words}",
	"No spelling errors",
	"No suggestions",
	"&Ignore",
	"&Add to dictionary",
	"&Discord menu",
	"Ignored: {word}",
	"Added to dictionary: {word}",
	"Element not visible, menu not opened",
	"Discord: report the voice connection ping",
	"Ping unavailable",
	"Not connected to a voice channel",
	"Go to recent messages",
	"Recent messages",
	"Discord is not responding",
	"Focus still in a text field, key not sent",
	"Discord App Access: installation failed, the file is in {path}",
	"Discord: open the sixth server",
	"Discord: mute or deafen, then report the new state",
	"Discord: open the context menu of the current element",
	"Discord is not in the foreground, menu not opened",
	"Discord: turn browse mode on or off in Discord",
	"Browse mode on in Discord",
	"Browse mode off in Discord, Discord keyboard navigation",
	"Use &browse mode in the new Discord app",
	"Check for &updates on GitHub automatically",
	"Discord App Access pre-release {new} is available (installed: {old}).\nPre-releases are less tested and may have more bugs than stable versions.\nDownload and install it now?",
	"Also offer &pre-release versions (test versions)",
	"Check for a &stable update",
	"Check for a pre-&release",
	"No menu for this element",
	"Element no longer in the page",
	"Discord App Access {version} is already installed, restart NVDA to use it",
	"Discord App Access is updated by the Add-on Store",
	"This command is for the new Discord app",
	"New messages: {count}",
	"No messages here",
	"No older message loaded",
	"Nobody is typing",
	"Discord: turn the automatic reading of new messages on or off",
	"New messages are read automatically",
	"New messages are not read automatically",
	"Discord: read the last message, then the previous ones, without moving",
	"Discord: read the next message, up to the last one, without moving",
	"Discord: report who is typing",
	"Read &new messages of the open channel automatically",
	"Report who is &typing in the open conversation",
]

# Dans l'ordre de PHRASES.
TRADUCTIONS = {
	"fr": [
		"Menu, refais la flèche",
		"{name}, sous-menu",
		"Discord : revenir sur la dernière option du menu",
		"Aucun menu à retrouver",
		"Discord : écrire un rapport sur l'élément et le menu en cours",
		"Rapport Discord impossible",
		"Rapport Discord enregistré",
		"Discord App Access est à jour ({version})",
		"Discord App Access : impossible de chercher une mise à jour",
		"La version {new} de Discord App Access est disponible (installée : {old}).\nLa télécharger et l'installer maintenant ?",
		"Mise à jour de Discord App Access",
		"Téléchargement de Discord App Access {version}",
		"Discord App Access : échec du téléchargement",
		"Discord App Access : chercher une mise à jour sur GitHub",
		"Recherche d'une mise à jour",
		"{name}, activé",
		"{name}, désactivé",
		"Actualisé",
		"Discord : énumérer les fautes d'orthographe de la zone d'écriture",
		"Pas dans une zone d'écriture",
		"Correcteur de Windows indisponible",
		"Fautes : {words}",
		"Aucune faute",
		"Aucune proposition",
		"&Ignorer",
		"&Ajouter au dictionnaire",
		"Menu de &Discord",
		"Ignoré : {word}",
		"Ajouté au dictionnaire : {word}",
		"Élément pas visible, menu non ouvert",
		"Discord : dire le ping de la connexion vocale",
		"Ping indisponible",
		"Pas connecté à un salon vocal",
		"Aller aux messages récents",
		"Messages récents",
		"Discord ne répond pas",
		"Focus encore dans une zone d'écriture, touche non envoyée",
		"Discord App Access : échec de l'installation, le fichier est dans {path}",
		"Discord : ouvrir le 6e serveur",
		"Discord : couper le micro ou le son, puis dire le nouvel état",
		"Discord : ouvrir le menu contextuel de l'élément en cours",
		"Discord n'est pas au premier plan, menu non ouvert",
		"Discord : activer ou désactiver le mode navigation dans Discord",
		"Mode navigation activé dans Discord",
		"Mode navigation désactivé dans Discord, navigation au clavier de Discord",
		"Utiliser le mode &navigation dans la nouvelle application Discord",
		"Chercher automatiquement une mise à jour sur &GitHub",
		"La préversion {new} de Discord App Access est disponible (installée : {old}).\nLes préversions sont moins testées et peuvent avoir plus de bugs que les versions stables.\nLa télécharger et l'installer maintenant ?",
		"Proposer aussi les &préversions (versions d'essai)",
		"Chercher une mise à jour &stable",
		"&Chercher une préversion",
		"Pas de menu pour cet élément",
		"Cet élément n'est plus dans la page",
		"Discord App Access {version} est déjà installée, relance NVDA pour l'utiliser",
		"Discord App Access est mis à jour par l'Add-on Store",
		"Cette commande est pour la nouvelle application Discord",
		"Nouveaux messages : {count}",
		"Pas de messages ici",
		"Pas de message plus ancien chargé",
		"Personne n'écrit",
		"Discord : activer ou désactiver la lecture automatique des nouveaux messages",
		"Les nouveaux messages sont lus automatiquement",
		"Les nouveaux messages ne sont pas lus automatiquement",
		"Discord : lire le dernier message, puis les précédents, sans bouger",
		"Discord : lire le message suivant, jusqu'au dernier, sans bouger",
		"Discord : dire qui est en train d'écrire",
		"Lire automatiquement les nouveaux &messages du salon ouvert",
		"&Dire qui est en train d'écrire dans la conversation ouverte",
	],
	"de": [
		"Menü, Pfeiltaste erneut drücken",
		"{name}, Untermenü",
		"Discord: zur letzten Menüoption zurückkehren",
		"Kein Menü zum Zurückkehren",
		"Discord: Bericht über das aktuelle Element und Menü schreiben",
		"Discord-Bericht fehlgeschlagen",
		"Discord-Bericht gespeichert",
		"Discord App Access ist aktuell ({version})",
		"Discord App Access: Suche nach Updates nicht möglich",
		"Discord App Access Version {new} ist verfügbar (installiert: {old}).\nJetzt herunterladen und installieren?",
		"Discord App Access Update",
		"Discord App Access {version} wird heruntergeladen",
		"Discord App Access: Download fehlgeschlagen",
		"Discord App Access: auf GitHub nach Updates suchen",
		"Suche nach Updates",
		"{name}, an",
		"{name}, aus",
		"Aktualisiert",
		"Discord: Rechtschreibfehler des Nachrichtenfelds auflisten",
		"Nicht in einem Textfeld",
		"Windows-Rechtschreibprüfung nicht verfügbar",
		"Rechtschreibfehler: {words}",
		"Keine Rechtschreibfehler",
		"Keine Vorschläge",
		"&Ignorieren",
		"&Zum Wörterbuch hinzufügen",
		"&Discord-Menü",
		"Ignoriert: {word}",
		"Zum Wörterbuch hinzugefügt: {word}",
		"Element nicht sichtbar, Menü nicht geöffnet",
		"Discord: Ping der Sprachverbindung ansagen",
		"Ping nicht verfügbar",
		"Nicht mit einem Sprachkanal verbunden",
		"Zu den neuesten Nachrichten",
		"Neueste Nachrichten",
		"Discord reagiert nicht",
		"Fokus noch in einem Textfeld, Taste nicht gesendet",
		"Discord App Access: Installation fehlgeschlagen, die Datei befindet sich in {path}",
		"Discord: sechsten Server öffnen",
		"Discord: Mikrofon oder Ton stummschalten, dann den neuen Zustand ansagen",
		"Discord: Kontextmenü des aktuellen Elements öffnen",
		"Discord ist nicht im Vordergrund, Menü nicht geöffnet",
		"Discord: Lesemodus in Discord ein- oder ausschalten",
		"Lesemodus in Discord ein",
		"Lesemodus in Discord aus, Tastaturnavigation von Discord",
		"&Lesemodus in der neuen Discord-App verwenden",
		"Automatisch auf GitHub nach &Updates suchen",
		"Discord App Access Vorabversion {new} ist verfügbar (installiert: {old}).\nVorabversionen sind weniger getestet und können mehr Fehler enthalten als stabile Versionen.\nJetzt herunterladen und installieren?",
		"Auch &Vorabversionen (Testversionen) anbieten",
		"Nach &stabiler Version suchen",
		"&Nach Vorabversion suchen",
		"Kein Menü für dieses Element",
		"Element nicht mehr auf der Seite",
		"Discord App Access {version} ist bereits installiert, NVDA neu starten, um es zu verwenden",
		"Discord App Access wird über den Add-on-Store aktualisiert",
		"Dieser Befehl ist für die neue Discord-App",
		"Neue Nachrichten: {count}",
		"Hier gibt es keine Nachrichten",
		"Keine ältere Nachricht geladen",
		"Niemand schreibt gerade",
		"Discord: automatisches Vorlesen neuer Nachrichten ein- oder ausschalten",
		"Neue Nachrichten werden automatisch vorgelesen",
		"Neue Nachrichten werden nicht automatisch vorgelesen",
		"Discord: letzte Nachricht vorlesen, dann die vorherigen, ohne die Position zu ändern",
		"Discord: nächste Nachricht vorlesen, bis zur letzten, ohne die Position zu ändern",
		"Discord: ansagen, wer gerade schreibt",
		"Neue Nachrichten des geöffneten Kanals &automatisch vorlesen",
		"Ansagen, wer in der geöffneten Unterhaltung &tippt",
	],
	"es": [
		"Menú, pulsa la flecha otra vez",
		"{name}, submenú",
		"Discord: volver a la última opción del menú",
		"No hay ningún menú al que volver",
		"Discord: escribir un informe sobre el elemento y el menú actuales",
		"No se pudo crear el informe de Discord",
		"Informe de Discord guardado",
		"Discord App Access está actualizado ({version})",
		"Discord App Access: no se pudo buscar actualizaciones",
		"La versión {new} de Discord App Access está disponible (instalada: {old}).\n¿Descargarla e instalarla ahora?",
		"Actualización de Discord App Access",
		"Descargando Discord App Access {version}",
		"Discord App Access: error en la descarga",
		"Discord App Access: buscar actualizaciones en GitHub",
		"Buscando actualizaciones",
		"{name}, activado",
		"{name}, desactivado",
		"Actualizado",
		"Discord: enumerar las faltas de ortografía del campo de mensaje",
		"No estás en un campo de texto",
		"Corrector ortográfico de Windows no disponible",
		"Faltas de ortografía: {words}",
		"Sin faltas de ortografía",
		"Sin sugerencias",
		"&Omitir",
		"&Agregar al diccionario",
		"Menú de &Discord",
		"Omitido: {word}",
		"Agregado al diccionario: {word}",
		"Elemento no visible, menú no abierto",
		"Discord: anunciar el ping de la conexión de voz",
		"Ping no disponible",
		"No conectado a un canal de voz",
		"Ir a los mensajes recientes",
		"Mensajes recientes",
		"Discord no responde",
		"El foco sigue en un campo de texto, tecla no enviada",
		"Discord App Access: error de instalación, el archivo está en {path}",
		"Discord: abrir el sexto servidor",
		"Discord: silenciar el micrófono o el sonido y anunciar el nuevo estado",
		"Discord: abrir el menú contextual del elemento actual",
		"Discord no está en primer plano, menú no abierto",
		"Discord: activar o desactivar el modo exploración en Discord",
		"Modo exploración activado en Discord",
		"Modo exploración desactivado en Discord, navegación con teclado de Discord",
		"Usar el modo &exploración en la nueva aplicación de Discord",
		"Buscar &actualizaciones en GitHub automáticamente",
		"La preversión {new} de Discord App Access está disponible (instalada: {old}).\nLas preversiones están menos probadas y pueden tener más errores que las versiones estables.\n¿Descargarla e instalarla ahora?",
		"Ofrecer también &preversiones (versiones de prueba)",
		"&Buscar una versión estable",
		"Buscar una p&reversión",
		"Este elemento no tiene menú",
		"El elemento ya no está en la página",
		"Discord App Access {version} ya está instalado, reinicia NVDA para usarlo",
		"Discord App Access se actualiza desde la Tienda de complementos",
		"Esta orden es para la nueva aplicación de Discord",
		"Mensajes nuevos: {count}",
		"No hay mensajes aquí",
		"No hay ningún mensaje anterior cargado",
		"Nadie está escribiendo",
		"Discord: activar o desactivar la lectura automática de los mensajes nuevos",
		"Los mensajes nuevos se leen automáticamente",
		"Los mensajes nuevos no se leen automáticamente",
		"Discord: leer el último mensaje y luego los anteriores, sin moverse",
		"Discord: leer el mensaje siguiente, hasta el último, sin moverse",
		"Discord: decir quién está escribiendo",
		"&Leer automáticamente los mensajes nuevos del canal abierto",
		"&Decir quién está escribiendo en la conversación abierta",
	],
	"pt_BR": [
		"Menu, pressione a seta novamente",
		"{name}, submenu",
		"Discord: voltar à última opção do menu",
		"Nenhum menu para voltar",
		"Discord: gravar um relatório sobre o elemento e o menu atuais",
		"Falha ao gravar o relatório do Discord",
		"Relatório do Discord salvo",
		"Discord App Access está atualizado ({version})",
		"Discord App Access: não foi possível procurar atualizações",
		"A versão {new} do Discord App Access está disponível (instalada: {old}).\nBaixar e instalar agora?",
		"Atualização do Discord App Access",
		"Baixando Discord App Access {version}",
		"Discord App Access: falha no download",
		"Discord App Access: procurar atualizações no GitHub",
		"Procurando atualizações",
		"{name}, ativado",
		"{name}, desativado",
		"Atualizado",
		"Discord: listar os erros de ortografia do campo de mensagem",
		"Não está em um campo de texto",
		"Verificador ortográfico do Windows indisponível",
		"Erros de ortografia: {words}",
		"Nenhum erro de ortografia",
		"Nenhuma sugestão",
		"&Ignorar",
		"&Adicionar ao dicionário",
		"Menu do &Discord",
		"Ignorado: {word}",
		"Adicionado ao dicionário: {word}",
		"Elemento não visível, menu não aberto",
		"Discord: informar o ping da conexão de voz",
		"Ping indisponível",
		"Não conectado a um canal de voz",
		"Ir para as mensagens recentes",
		"Mensagens recentes",
		"O Discord não está respondendo",
		"O foco ainda está em um campo de texto, tecla não enviada",
		"Discord App Access: falha na instalação, o arquivo está em {path}",
		"Discord: abrir o sexto servidor",
		"Discord: silenciar o microfone ou o áudio e informar o novo estado",
		"Discord: abrir o menu de contexto do elemento atual",
		"O Discord não está em primeiro plano, menu não aberto",
		"Discord: ativar ou desativar o modo de navegação no Discord",
		"Modo de navegação ativado no Discord",
		"Modo de navegação desativado no Discord, navegação pelo teclado do Discord",
		"Usar o modo de &navegação no novo aplicativo do Discord",
		"Procurar &atualizações no GitHub automaticamente",
		"O pré-lançamento {new} do Discord App Access está disponível (instalado: {old}).\nOs pré-lançamentos são menos testados e podem ter mais erros do que as versões estáveis.\nBaixar e instalar agora?",
		"Oferecer também &pré-lançamentos (versões de teste)",
		"Procurar uma versão &estável",
		"Procurar um pré-&lançamento",
		"Nenhum menu para este elemento",
		"O elemento não está mais na página",
		"Discord App Access {version} já está instalado, reinicie o NVDA para usá-lo",
		"Discord App Access é atualizado pela Add-on Store",
		"Este comando é para o novo aplicativo do Discord",
		"Mensagens novas: {count}",
		"Não há mensagens aqui",
		"Nenhuma mensagem mais antiga carregada",
		"Ninguém está digitando",
		"Discord: ativar ou desativar a leitura automática das mensagens novas",
		"As mensagens novas são lidas automaticamente",
		"As mensagens novas não são lidas automaticamente",
		"Discord: ler a última mensagem e depois as anteriores, sem sair do lugar",
		"Discord: ler a mensagem seguinte, até a última, sem sair do lugar",
		"Discord: dizer quem está digitando",
		"Ler automaticamente as &mensagens novas do canal aberto",
		"&Dizer quem está digitando na conversa aberta",
	],
	"it": [
		"Menu, premi di nuovo la freccia",
		"{name}, sottomenu",
		"Discord: torna all'ultima opzione del menu",
		"Nessun menu a cui tornare",
		"Discord: scrivi un rapporto sull'elemento e sul menu correnti",
		"Impossibile scrivere il rapporto di Discord",
		"Rapporto di Discord salvato",
		"Discord App Access è aggiornato ({version})",
		"Discord App Access: impossibile cercare aggiornamenti",
		"La versione {new} di Discord App Access è disponibile (installata: {old}).\nScaricarla e installarla ora?",
		"Aggiornamento di Discord App Access",
		"Download di Discord App Access {version}",
		"Discord App Access: download non riuscito",
		"Discord App Access: cerca aggiornamenti su GitHub",
		"Ricerca di aggiornamenti",
		"{name}, attivato",
		"{name}, disattivato",
		"Aggiornato",
		"Discord: elenca gli errori di ortografia del campo del messaggio",
		"Non in un campo di testo",
		"Controllo ortografico di Windows non disponibile",
		"Errori di ortografia: {words}",
		"Nessun errore di ortografia",
		"Nessun suggerimento",
		"&Ignora",
		"&Aggiungi al dizionario",
		"Menu di &Discord",
		"Ignorato: {word}",
		"Aggiunto al dizionario: {word}",
		"Elemento non visibile, menu non aperto",
		"Discord: annuncia il ping della connessione vocale",
		"Ping non disponibile",
		"Non connesso a un canale vocale",
		"Vai ai messaggi recenti",
		"Messaggi recenti",
		"Discord non risponde",
		"Il focus è ancora in un campo di testo, tasto non inviato",
		"Discord App Access: installazione non riuscita, il file è in {path}",
		"Discord: apri il sesto server",
		"Discord: disattiva il microfono o l'audio e annuncia il nuovo stato",
		"Discord: apri il menu contestuale dell'elemento corrente",
		"Discord non è in primo piano, menu non aperto",
		"Discord: attiva o disattiva la modalità navigazione in Discord",
		"Modalità navigazione attiva in Discord",
		"Modalità navigazione disattivata in Discord, navigazione da tastiera di Discord",
		"Usa la modalità &navigazione nella nuova app di Discord",
		"Cerca automaticamente &aggiornamenti su GitHub",
		"L'anteprima {new} di Discord App Access è disponibile (installata: {old}).\nLe anteprime sono meno testate e possono avere più errori delle versioni stabili.\nScaricarla e installarla ora?",
		"Proponi anche le &versioni in anteprima (versioni di prova)",
		"Cerca una versione &stabile",
		"&Cerca una versione in anteprima",
		"Nessun menu per questo elemento",
		"L'elemento non è più nella pagina",
		"Discord App Access {version} è già installato, riavvia NVDA per usarlo",
		"Discord App Access viene aggiornato dall'Add-on Store",
		"Questo comando è per la nuova app di Discord",
		"Nuovi messaggi: {count}",
		"Nessun messaggio qui",
		"Nessun messaggio precedente caricato",
		"Nessuno sta scrivendo",
		"Discord: attiva o disattiva la lettura automatica dei nuovi messaggi",
		"I nuovi messaggi vengono letti automaticamente",
		"I nuovi messaggi non vengono letti automaticamente",
		"Discord: leggi l'ultimo messaggio, poi i precedenti, senza spostarti",
		"Discord: leggi il messaggio successivo, fino all'ultimo, senza spostarti",
		"Discord: annuncia chi sta scrivendo",
		"&Leggi automaticamente i nuovi messaggi del canale aperto",
		"Annuncia chi sta sc&rivendo nella conversazione aperta",
	],
	"nl": [
		"Menu, druk opnieuw op de pijl",
		"{name}, submenu",
		"Discord: terug naar de laatste menuoptie",
		"Geen menu om naar terug te keren",
		"Discord: een rapport schrijven over het huidige element en menu",
		"Discord-rapport mislukt",
		"Discord-rapport opgeslagen",
		"Discord App Access is up-to-date ({version})",
		"Discord App Access: kan niet naar updates zoeken",
		"Discord App Access versie {new} is beschikbaar (geïnstalleerd: {old}).\nNu downloaden en installeren?",
		"Discord App Access-update",
		"Discord App Access {version} wordt gedownload",
		"Discord App Access: downloaden mislukt",
		"Discord App Access: naar updates zoeken op GitHub",
		"Zoeken naar updates",
		"{name}, aan",
		"{name}, uit",
		"Vernieuwd",
		"Discord: spelfouten van het berichtveld opsommen",
		"Niet in een tekstveld",
		"Windows-spellingcontrole niet beschikbaar",
		"Spelfouten: {words}",
		"Geen spelfouten",
		"Geen suggesties",
		"&Negeren",
		"&Toevoegen aan woordenboek",
		"&Discord-menu",
		"Genegeerd: {word}",
		"Toegevoegd aan woordenboek: {word}",
		"Element niet zichtbaar, menu niet geopend",
		"Discord: ping van de spraakverbinding melden",
		"Ping niet beschikbaar",
		"Niet verbonden met een spraakkanaal",
		"Naar recente berichten",
		"Recente berichten",
		"Discord reageert niet",
		"Focus staat nog in een tekstveld, toets niet verzonden",
		"Discord App Access: installatie mislukt, het bestand staat in {path}",
		"Discord: de zesde server openen",
		"Discord: microfoon of geluid dempen en de nieuwe status melden",
		"Discord: het contextmenu van het huidige element openen",
		"Discord staat niet op de voorgrond, menu niet geopend",
		"Discord: bladermodus in Discord in- of uitschakelen",
		"Bladermodus aan in Discord",
		"Bladermodus uit in Discord, toetsenbordnavigatie van Discord",
		"&Bladermodus gebruiken in de nieuwe Discord-app",
		"Automatisch op &updates controleren op GitHub",
		"Discord App Access pre-release {new} is beschikbaar (geïnstalleerd: {old}).\nPre-releases zijn minder getest en kunnen meer bugs bevatten dan stabiele versies.\nNu downloaden en installeren?",
		"Ook &pre-releases aanbieden (testversies)",
		"&Stabiele versie zoeken",
		"Pre-&release zoeken",
		"Geen menu voor dit element",
		"Element staat niet meer op de pagina",
		"Discord App Access {version} is al geïnstalleerd, start NVDA opnieuw om het te gebruiken",
		"Discord App Access wordt bijgewerkt door de Add-on Store",
		"Deze opdracht is voor de nieuwe Discord-app",
		"Nieuwe berichten: {count}",
		"Geen berichten hier",
		"Geen ouder bericht geladen",
		"Niemand is aan het typen",
		"Discord: automatisch voorlezen van nieuwe berichten in- of uitschakelen",
		"Nieuwe berichten worden automatisch voorgelezen",
		"Nieuwe berichten worden niet automatisch voorgelezen",
		"Discord: het laatste bericht voorlezen, daarna de vorige, zonder te verplaatsen",
		"Discord: het volgende bericht voorlezen, tot het laatste, zonder te verplaatsen",
		"Discord: melden wie er aan het typen is",
		"&Nieuwe berichten van het geopende kanaal automatisch voorlezen",
		"&Melden wie er aan het typen is in het geopende gesprek",
	],
	"pl": [
		"Menu, naciśnij strzałkę ponownie",
		"{name}, podmenu",
		"Discord: wróć do ostatniej opcji menu",
		"Brak menu, do którego można wrócić",
		"Discord: zapisz raport o bieżącym elemencie i menu",
		"Nie udało się zapisać raportu Discord",
		"Raport Discord zapisany",
		"Discord App Access jest aktualny ({version})",
		"Discord App Access: nie można sprawdzić aktualizacji",
		"Dostępna jest wersja {new} Discord App Access (zainstalowana: {old}).\nPobrać i zainstalować teraz?",
		"Aktualizacja Discord App Access",
		"Pobieranie Discord App Access {version}",
		"Discord App Access: pobieranie nie powiodło się",
		"Discord App Access: sprawdź aktualizacje na GitHub",
		"Sprawdzanie aktualizacji",
		"{name}, włączone",
		"{name}, wyłączone",
		"Odświeżono",
		"Discord: wyświetl błędy pisowni w polu wiadomości",
		"Nie w polu tekstowym",
		"Sprawdzanie pisowni systemu Windows jest niedostępne",
		"Błędy pisowni: {words}",
		"Brak błędów pisowni",
		"Brak sugestii",
		"&Ignoruj",
		"&Dodaj do słownika",
		"&Menu Discorda",
		"Zignorowano: {word}",
		"Dodano do słownika: {word}",
		"Element niewidoczny, menu nie zostało otwarte",
		"Discord: odczytaj ping połączenia głosowego",
		"Ping niedostępny",
		"Brak połączenia z kanałem głosowym",
		"Przejdź do najnowszych wiadomości",
		"Najnowsze wiadomości",
		"Discord nie odpowiada",
		"Fokus nadal w polu tekstowym, klawisz nie został wysłany",
		"Discord App Access: instalacja nie powiodła się, plik znajduje się w {path}",
		"Discord: otwórz szósty serwer",
		"Discord: wycisz mikrofon lub dźwięk, a następnie odczytaj nowy stan",
		"Discord: otwórz menu kontekstowe bieżącego elementu",
		"Discord nie jest na pierwszym planie, menu nie zostało otwarte",
		"Discord: włącz lub wyłącz tryb przeglądania w aplikacji Discord",
		"Tryb przeglądania włączony w aplikacji Discord",
		"Tryb przeglądania wyłączony w aplikacji Discord, nawigacja klawiaturą aplikacji Discord",
		"Używaj trybu &przeglądania w nowej aplikacji Discord",
		"Automatycznie sprawdzaj &aktualizacje na GitHub",
		"Dostępna jest wersja wstępna {new} Discord App Access (zainstalowana: {old}).\nWersje wstępne są mniej przetestowane i mogą mieć więcej błędów niż wersje stabilne.\nPobrać i zainstalować teraz?",
		"Oferuj także &wersje wstępne (wersje testowe)",
		"Szukaj &stabilnej wersji",
		"Szukaj wersji ws&tępnej",
		"Brak menu dla tego elementu",
		"Elementu nie ma już na stronie",
		"Discord App Access {version} jest już zainstalowany, uruchom NVDA ponownie, aby go używać",
		"Discord App Access jest aktualizowany przez Add-on Store",
		"To polecenie jest dla nowej aplikacji Discord",
		"Nowe wiadomości: {count}",
		"Brak wiadomości w tym miejscu",
		"Nie wczytano starszej wiadomości",
		"Nikt nie pisze",
		"Discord: włącz lub wyłącz automatyczne czytanie nowych wiadomości",
		"Nowe wiadomości są czytane automatycznie",
		"Nowe wiadomości nie są czytane automatycznie",
		"Discord: przeczytaj ostatnią wiadomość, potem poprzednie, bez zmiany miejsca",
		"Discord: przeczytaj następną wiadomość, aż do ostatniej, bez zmiany miejsca",
		"Discord: powiedz, kto pisze",
		"&Czytaj automatycznie nowe wiadomości z otwartego kanału",
		"&Mów, kto pisze w otwartej rozmowie",
	],
	"ru": [
		"Меню, нажмите стрелку ещё раз",
		"{name}, подменю",
		"Discord: вернуться к последнему пункту меню",
		"Нет меню для возврата",
		"Discord: записать отчёт о текущем элементе и меню",
		"Не удалось записать отчёт Discord",
		"Отчёт Discord сохранён",
		"Discord App Access обновлён ({version})",
		"Discord App Access: не удалось проверить обновления",
		"Доступна версия {new} Discord App Access (установлена: {old}).\nЗагрузить и установить сейчас?",
		"Обновление Discord App Access",
		"Загрузка Discord App Access {version}",
		"Discord App Access: ошибка загрузки",
		"Discord App Access: проверить обновления на GitHub",
		"Проверка обновлений",
		"{name}, вкл.",
		"{name}, выкл.",
		"Обновлено",
		"Discord: перечислить орфографические ошибки в поле сообщения",
		"Не в текстовом поле",
		"Проверка орфографии Windows недоступна",
		"Орфографические ошибки: {words}",
		"Орфографических ошибок нет",
		"Нет вариантов",
		"&Пропустить",
		"&Добавить в словарь",
		"&Меню Discord",
		"Пропущено: {word}",
		"Добавлено в словарь: {word}",
		"Элемент не виден, меню не открыто",
		"Discord: сообщить пинг голосового соединения",
		"Пинг недоступен",
		"Нет подключения к голосовому каналу",
		"К последним сообщениям",
		"Последние сообщения",
		"Discord не отвечает",
		"Фокус всё ещё в текстовом поле, клавиша не отправлена",
		"Discord App Access: не удалось установить, файл находится в {path}",
		"Discord: открыть шестой сервер",
		"Discord: отключить микрофон или звук, затем сообщить новое состояние",
		"Discord: открыть контекстное меню текущего элемента",
		"Discord не на переднем плане, меню не открыто",
		"Discord: включить или выключить режим обзора в Discord",
		"Режим обзора включён в Discord",
		"Режим обзора выключен в Discord, навигация с клавиатуры Discord",
		"Использовать &режим обзора в новом приложении Discord",
		"Автоматически проверять &обновления на GitHub",
		"Доступна предварительная версия {new} Discord App Access (установлена: {old}).\nПредварительные версии менее протестированы и могут содержать больше ошибок, чем стабильные.\nЗагрузить и установить сейчас?",
		"Предлагать также &предварительные версии (тестовые версии)",
		"Найти &стабильную версию",
		"Найти предварительную &версию",
		"Для этого элемента нет меню",
		"Элемента больше нет на странице",
		"Discord App Access {version} уже установлен, перезапустите NVDA, чтобы его использовать",
		"Discord App Access обновляется через Магазин дополнений",
		"Эта команда предназначена для нового приложения Discord",
		"Новых сообщений: {count}",
		"Здесь нет сообщений",
		"Более старые сообщения не загружены",
		"Никто не печатает",
		"Discord: включить или выключить автоматическое чтение новых сообщений",
		"Новые сообщения читаются автоматически",
		"Новые сообщения не читаются автоматически",
		"Discord: прочитать последнее сообщение, затем предыдущие, не перемещаясь",
		"Discord: прочитать следующее сообщение, вплоть до последнего, не перемещаясь",
		"Discord: сообщить, кто печатает",
		"&Автоматически читать новые сообщения открытого канала",
		"Сообщать, &кто печатает в открытой беседе",
	],
	"uk": [
		"Меню, натисніть стрілку ще раз",
		"{name}, підменю",
		"Discord: повернутися до останнього пункту меню",
		"Немає меню для повернення",
		"Discord: записати звіт про поточний елемент і меню",
		"Не вдалося записати звіт Discord",
		"Звіт Discord збережено",
		"Discord App Access оновлено ({version})",
		"Discord App Access: не вдалося перевірити оновлення",
		"Доступна версія {new} Discord App Access (встановлено: {old}).\nЗавантажити й встановити зараз?",
		"Оновлення Discord App Access",
		"Завантаження Discord App Access {version}",
		"Discord App Access: помилка завантаження",
		"Discord App Access: перевірити оновлення на GitHub",
		"Перевірка оновлень",
		"{name}, увімк.",
		"{name}, вимк.",
		"Оновлено",
		"Discord: перелічити орфографічні помилки в полі повідомлення",
		"Не в текстовому полі",
		"Перевірка правопису Windows недоступна",
		"Орфографічні помилки: {words}",
		"Орфографічних помилок немає",
		"Немає варіантів",
		"&Пропустити",
		"&Додати до словника",
		"&Меню Discord",
		"Пропущено: {word}",
		"Додано до словника: {word}",
		"Елемент не видно, меню не відкрито",
		"Discord: повідомити пінг голосового з'єднання",
		"Пінг недоступний",
		"Немає з'єднання з голосовим каналом",
		"До останніх повідомлень",
		"Останні повідомлення",
		"Discord не відповідає",
		"Фокус досі в текстовому полі, клавішу не надіслано",
		"Discord App Access: не вдалося встановити, файл розташований у {path}",
		"Discord: відкрити шостий сервер",
		"Discord: вимкнути мікрофон або звук, потім повідомити новий стан",
		"Discord: відкрити контекстне меню поточного елемента",
		"Discord не на передньому плані, меню не відкрито",
		"Discord: увімкнути або вимкнути режим огляду в Discord",
		"Режим огляду ввімкнено в Discord",
		"Режим огляду вимкнено в Discord, навігація клавіатурою Discord",
		"Використовувати &режим огляду в новій програмі Discord",
		"Автоматично перевіряти &оновлення на GitHub",
		"Доступна попередня версія {new} Discord App Access (встановлено: {old}).\nПопередні версії менш протестовані й можуть містити більше помилок, ніж стабільні.\nЗавантажити й встановити зараз?",
		"Пропонувати також &попередні версії (тестові версії)",
		"Знайти &стабільну версію",
		"Знайти попередню &версію",
		"Для цього елемента немає меню",
		"Елемента більше немає на сторінці",
		"Discord App Access {version} уже встановлено, перезапустіть NVDA, щоб його використовувати",
		"Discord App Access оновлюється через Add-on Store",
		"Ця команда призначена для нової програми Discord",
		"Нових повідомлень: {count}",
		"Тут немає повідомлень",
		"Старіших повідомлень не завантажено",
		"Ніхто не пише",
		"Discord: увімкнути або вимкнути автоматичне читання нових повідомлень",
		"Нові повідомлення читаються автоматично",
		"Нові повідомлення не читаються автоматично",
		"Discord: прочитати останнє повідомлення, потім попередні, не переміщуючись",
		"Discord: прочитати наступне повідомлення, аж до останнього, не переміщуючись",
		"Discord: повідомити, хто пише",
		"&Автоматично читати нові повідомлення відкритого каналу",
		"Повідомляти, &хто пише у відкритій розмові",
	],
	"tr": [
		"Menü, ok tuşuna yeniden basın",
		"{name}, alt menü",
		"Discord: son menü seçeneğine dön",
		"Dönülecek menü yok",
		"Discord: geçerli öğe ve menü hakkında rapor yaz",
		"Discord raporu yazılamadı",
		"Discord raporu kaydedildi",
		"Discord App Access güncel ({version})",
		"Discord App Access: güncellemeler denetlenemedi",
		"Discord App Access {new} sürümü mevcut (yüklü: {old}).\nŞimdi indirilip yüklensin mi?",
		"Discord App Access güncellemesi",
		"Discord App Access {version} indiriliyor",
		"Discord App Access: indirme başarısız",
		"Discord App Access: GitHub'da güncellemeleri denetle",
		"Güncellemeler denetleniyor",
		"{name}, açık",
		"{name}, kapalı",
		"Yenilendi",
		"Discord: ileti alanındaki yazım hatalarını listele",
		"Metin alanında değil",
		"Windows yazım denetleyicisi kullanılamıyor",
		"Yazım hataları: {words}",
		"Yazım hatası yok",
		"Öneri yok",
		"&Yoksay",
		"Sözlüğe &ekle",
		"&Discord menüsü",
		"Yoksayıldı: {word}",
		"Sözlüğe eklendi: {word}",
		"Öğe görünmüyor, menü açılmadı",
		"Discord: ses bağlantısının ping değerini bildir",
		"Ping kullanılamıyor",
		"Bir ses kanalına bağlı değil",
		"Son mesajlara git",
		"Son mesajlar",
		"Discord yanıt vermiyor",
		"Odak hâlâ bir metin alanında, tuş gönderilmedi",
		"Discord App Access: kurulum başarısız, dosya {path} konumunda",
		"Discord: altıncı sunucuyu aç",
		"Discord: mikrofonu veya sesi kapat, ardından yeni durumu bildir",
		"Discord: geçerli öğenin bağlam menüsünü aç",
		"Discord ön planda değil, menü açılmadı",
		"Discord: Discord'da tarama kipini aç veya kapat",
		"Discord'da tarama kipi açık",
		"Discord'da tarama kipi kapalı, Discord klavye gezinmesi",
		"Yeni Discord uygulamasında &tarama kipini kullan",
		"GitHub'da &güncellemeleri otomatik denetle",
		"Discord App Access {new} ön sürümü mevcut (yüklü: {old}).\nÖn sürümler daha az test edilmiştir ve kararlı sürümlerden daha fazla hata içerebilir.\nŞimdi indirilip yüklensin mi?",
		"Ön &sürümleri de sun (deneme sürümleri)",
		"&Kararlı sürümü denetle",
		"Ö&n sürümü denetle",
		"Bu öğe için menü yok",
		"Öğe artık sayfada değil",
		"Discord App Access {version} zaten yüklü, kullanmak için NVDA'yı yeniden başlatın",
		"Discord App Access, Add-on Store tarafından güncellenir",
		"Bu komut yeni Discord uygulaması içindir",
		"Yeni mesajlar: {count}",
		"Burada mesaj yok",
		"Daha eski mesaj yüklenmedi",
		"Kimse yazmıyor",
		"Discord: yeni mesajların otomatik okunmasını aç veya kapat",
		"Yeni mesajlar otomatik okunuyor",
		"Yeni mesajlar otomatik okunmuyor",
		"Discord: yerinden ayrılmadan son mesajı, sonra öncekileri oku",
		"Discord: yerinden ayrılmadan sonraki mesajı, sonuncuya kadar oku",
		"Discord: kimin yazdığını bildir",
		"&Açık kanaldaki yeni mesajları otomatik oku",
		"Açık konuşmada kimin &yazdığını bildir",
	],
	"cs": [
		"Nabídka, stiskněte šipku znovu",
		"{name}, podnabídka",
		"Discord: vrátit se na poslední položku nabídky",
		"Žádná nabídka, kam se vrátit",
		"Discord: zapsat zprávu o aktuálním prvku a nabídce",
		"Zprávu Discordu se nepodařilo zapsat",
		"Zpráva Discordu uložena",
		"Discord App Access je aktuální ({version})",
		"Discord App Access: nelze vyhledat aktualizace",
		"Je k dispozici verze {new} Discord App Access (nainstalována: {old}).\nStáhnout a nainstalovat nyní?",
		"Aktualizace Discord App Access",
		"Stahování Discord App Access {version}",
		"Discord App Access: stahování selhalo",
		"Discord App Access: vyhledat aktualizace na GitHubu",
		"Vyhledávání aktualizací",
		"{name}, zapnuto",
		"{name}, vypnuto",
		"Obnoveno",
		"Discord: vypsat pravopisné chyby v poli zprávy",
		"Ne v textovém poli",
		"Kontrola pravopisu Windows není k dispozici",
		"Pravopisné chyby: {words}",
		"Žádné pravopisné chyby",
		"Žádné návrhy",
		"&Ignorovat",
		"&Přidat do slovníku",
		"Nabídka &Discord",
		"Ignorováno: {word}",
		"Přidáno do slovníku: {word}",
		"Prvek není viditelný, nabídka nebyla otevřena",
		"Discord: oznámit ping hlasového připojení",
		"Ping není k dispozici",
		"Nejste připojeni k hlasovému kanálu",
		"Přejít na nejnovější zprávy",
		"Nejnovější zprávy",
		"Discord neodpovídá",
		"Fokus je stále v textovém poli, klávesa nebyla odeslána",
		"Discord App Access: instalace se nezdařila, soubor je v {path}",
		"Discord: otevřít šestý server",
		"Discord: ztlumit mikrofon nebo zvuk a oznámit nový stav",
		"Discord: otevřít kontextovou nabídku aktuální položky",
		"Discord není v popředí, nabídka nebyla otevřena",
		"Discord: zapnout nebo vypnout režim prohlížení v aplikaci Discord",
		"Režim prohlížení zapnut v aplikaci Discord",
		"Režim prohlížení vypnut v aplikaci Discord, klávesová navigace aplikace Discord",
		"Používat &režim prohlížení v nové aplikaci Discord",
		"Automaticky hledat &aktualizace na GitHubu",
		"Je k dispozici předběžná verze {new} Discord App Access (nainstalována: {old}).\nPředběžné verze jsou méně otestované a mohou mít více chyb než stabilní verze.\nStáhnout a nainstalovat nyní?",
		"Nabízet také &předběžné verze (testovací verze)",
		"Vyhledat &stabilní verzi",
		"&Vyhledat předběžnou verzi",
		"Tento prvek nemá žádnou nabídku",
		"Prvek už na stránce není",
		"Discord App Access {version} je už nainstalován, pro použití restartujte NVDA",
		"Discord App Access aktualizuje Katalog doplňků",
		"Tento příkaz je pro novou aplikaci Discord",
		"Nové zprávy: {count}",
		"Nejsou tu žádné zprávy",
		"Žádná starší zpráva není načtena",
		"Nikdo nepíše",
		"Discord: zapnout nebo vypnout automatické čtení nových zpráv",
		"Nové zprávy se čtou automaticky",
		"Nové zprávy se nečtou automaticky",
		"Discord: přečíst poslední zprávu a pak předchozí, bez přesunu",
		"Discord: přečíst další zprávu, až po poslední, bez přesunu",
		"Discord: oznámit, kdo píše",
		"Automaticky číst &nové zprávy otevřeného kanálu",
		"&Oznamovat, kdo píše v otevřené konverzaci",
	],
	"hu": [
		"Menü, nyomja meg újra a nyilat",
		"{name}, almenü",
		"Discord: vissza az utolsó menüponthoz",
		"Nincs menü, ahová vissza lehetne térni",
		"Discord: jelentés írása az aktuális elemről és menüről",
		"A Discord-jelentés írása sikertelen",
		"Discord-jelentés mentve",
		"A Discord App Access naprakész ({version})",
		"Discord App Access: nem sikerült frissítést keresni",
		"Elérhető a Discord App Access {new} verziója (telepítve: {old}).\nLetölti és telepíti most?",
		"Discord App Access frissítés",
		"Discord App Access {version} letöltése",
		"Discord App Access: a letöltés sikertelen",
		"Discord App Access: frissítés keresése a GitHubon",
		"Frissítés keresése",
		"{name}, be",
		"{name}, ki",
		"Frissítve",
		"Discord: az üzenetmező helyesírási hibáinak felsorolása",
		"Nem szövegmezőben van",
		"A Windows helyesírás-ellenőrzője nem érhető el",
		"Helyesírási hibák: {words}",
		"Nincs helyesírási hiba",
		"Nincs javaslat",
		"&Kihagyás",
		"&Hozzáadás a szótárhoz",
		"&Discord menü",
		"Kihagyva: {word}",
		"Hozzáadva a szótárhoz: {word}",
		"Az elem nem látható, a menü nem nyílt meg",
		"Discord: a hangkapcsolat pingjének bemondása",
		"A ping nem érhető el",
		"Nincs csatlakozva hangcsatornához",
		"Ugrás a legutóbbi üzenetekre",
		"Legutóbbi üzenetek",
		"A Discord nem válaszol",
		"A fókusz még szövegmezőben van, a billentyű nem lett elküldve",
		"Discord App Access: a telepítés sikertelen, a fájl itt található: {path}",
		"Discord: a hatodik szerver megnyitása",
		"Discord: mikrofon vagy hang némítása, majd az új állapot bemondása",
		"Discord: az aktuális elem helyi menüjének megnyitása",
		"A Discord nincs az előtérben, a menü nem nyílt meg",
		"Discord: böngészőmód be- vagy kikapcsolása a Discordban",
		"Böngészőmód bekapcsolva a Discordban",
		"Böngészőmód kikapcsolva a Discordban, a Discord billentyűzetes navigációja",
		"&Böngészőmód használata az új Discord alkalmazásban",
		"&Frissítések automatikus keresése a GitHubon",
		"Elérhető a Discord App Access {new} előzetes verziója (telepítve: {old}).\nAz előzetes verziók kevésbé teszteltek, és több hibát tartalmazhatnak a stabil verzióknál.\nLetölti és telepíti most?",
		"&Előzetes verziók (tesztverziók) felkínálása is",
		"&Stabil verzió keresése",
		"Előzetes &verzió keresése",
		"Ehhez az elemhez nincs menü",
		"Az elem már nincs az oldalon",
		"A Discord App Access {version} már telepítve van, a használatához indítsa újra az NVDA-t",
		"A Discord App Accesst az Add-on Store frissíti",
		"Ez a parancs az új Discord alkalmazáshoz való",
		"Új üzenetek: {count}",
		"Itt nincsenek üzenetek",
		"Nincs betöltve régebbi üzenet",
		"Senki sem ír",
		"Discord: az új üzenetek automatikus felolvasásának be- vagy kikapcsolása",
		"Az új üzenetek felolvasása automatikus",
		"Az új üzenetek felolvasása nem automatikus",
		"Discord: az utolsó, majd a korábbi üzenetek felolvasása helyváltoztatás nélkül",
		"Discord: a következő üzenet felolvasása az utolsóig, helyváltoztatás nélkül",
		"Discord: annak bemondása, hogy ki ír",
		"A megnyitott csatorna új ü&zeneteinek automatikus felolvasása",
		"Annak &jelzése, hogy ki ír a megnyitott beszélgetésben",
	],
	"ro": [
		"Meniu, apăsați din nou săgeata",
		"{name}, submeniu",
		"Discord: revenire la ultima opțiune din meniu",
		"Niciun meniu la care să reveniți",
		"Discord: scrie un raport despre elementul și meniul curent",
		"Raportul Discord nu a putut fi scris",
		"Raport Discord salvat",
		"Discord App Access este actualizat ({version})",
		"Discord App Access: nu s-au putut căuta actualizări",
		"Versiunea {new} a Discord App Access este disponibilă (instalată: {old}).\nO descărcați și o instalați acum?",
		"Actualizare Discord App Access",
		"Se descarcă Discord App Access {version}",
		"Discord App Access: descărcarea a eșuat",
		"Discord App Access: caută actualizări pe GitHub",
		"Se caută actualizări",
		"{name}, activat",
		"{name}, dezactivat",
		"Reîmprospătat",
		"Discord: listează greșelile de ortografie din câmpul de mesaj",
		"Nu sunteți într-un câmp de text",
		"Verificatorul ortografic Windows nu este disponibil",
		"Greșeli de ortografie: {words}",
		"Nicio greșeală de ortografie",
		"Nicio sugestie",
		"&Ignoră",
		"&Adaugă în dicționar",
		"Meniul &Discord",
		"Ignorat: {word}",
		"Adăugat în dicționar: {word}",
		"Elementul nu este vizibil, meniul nu a fost deschis",
		"Discord: anunță ping-ul conexiunii vocale",
		"Ping indisponibil",
		"Nu ești conectat la un canal vocal",
		"Mergi la mesajele recente",
		"Mesaje recente",
		"Discord nu răspunde",
		"Focalizarea este încă într-un câmp de text, tasta nu a fost trimisă",
		"Discord App Access: instalarea a eșuat, fișierul se află în {path}",
		"Discord: deschide al șaselea server",
		"Discord: dezactivează microfonul sau sunetul, apoi anunță noua stare",
		"Discord: deschide meniul contextual al elementului curent",
		"Discord nu este în prim-plan, meniul nu a fost deschis",
		"Discord: activează sau dezactivează modul de navigare în Discord",
		"Mod de navigare activat în Discord",
		"Mod de navigare dezactivat în Discord, navigarea de la tastatură din Discord",
		"Folosește modul de &navigare în noua aplicație Discord",
		"Caută automat &actualizări pe GitHub",
		"Versiunea preliminară {new} a Discord App Access este disponibilă (instalată: {old}).\nVersiunile preliminare sunt mai puțin testate și pot avea mai multe erori decât cele stabile.\nO descărcați și o instalați acum?",
		"Oferă și &versiuni preliminare (versiuni de test)",
		"Caută o versiune &stabilă",
		"&Caută o versiune preliminară",
		"Niciun meniu pentru acest element",
		"Elementul nu mai este în pagină",
		"Discord App Access {version} este deja instalat, repornește NVDA pentru a-l folosi",
		"Discord App Access este actualizat de Add-on Store",
		"Această comandă este pentru noua aplicație Discord",
		"Mesaje noi: {count}",
		"Nu sunt mesaje aici",
		"Niciun mesaj mai vechi încărcat",
		"Nimeni nu scrie",
		"Discord: activează sau dezactivează citirea automată a mesajelor noi",
		"Mesajele noi sunt citite automat",
		"Mesajele noi nu sunt citite automat",
		"Discord: citește ultimul mesaj, apoi pe cele anterioare, fără să te muți",
		"Discord: citește mesajul următor, până la ultimul, fără să te muți",
		"Discord: anunță cine scrie",
		"Citește automat &mesajele noi din canalul deschis",
		"Anunță cine sc&rie în conversația deschisă",
	],
	"fi": [
		"Valikko, paina nuolta uudelleen",
		"{name}, alivalikko",
		"Discord: palaa valikon viimeiseen vaihtoehtoon",
		"Ei valikkoa, johon palata",
		"Discord: kirjoita raportti nykyisestä elementistä ja valikosta",
		"Discord-raportin kirjoittaminen epäonnistui",
		"Discord-raportti tallennettu",
		"Discord App Access on ajan tasalla ({version})",
		"Discord App Access: päivityksiä ei voitu tarkistaa",
		"Discord App Access -versio {new} on saatavilla (asennettu: {old}).\nLadataanko ja asennetaanko se nyt?",
		"Discord App Access -päivitys",
		"Ladataan Discord App Access {version}",
		"Discord App Access: lataus epäonnistui",
		"Discord App Access: tarkista päivitykset GitHubista",
		"Tarkistetaan päivityksiä",
		"{name}, päällä",
		"{name}, pois",
		"Päivitetty",
		"Discord: luettele viestikentän kirjoitusvirheet",
		"Ei tekstikentässä",
		"Windowsin oikoluku ei ole käytettävissä",
		"Kirjoitusvirheet: {words}",
		"Ei kirjoitusvirheitä",
		"Ei ehdotuksia",
		"&Ohita",
		"&Lisää sanakirjaan",
		"&Discord-valikko",
		"Ohitettu: {word}",
		"Lisätty sanakirjaan: {word}",
		"Elementti ei ole näkyvissä, valikkoa ei avattu",
		"Discord: ilmoita puheyhteyden ping",
		"Ping ei ole saatavilla",
		"Ei yhteyttä puhekanavaan",
		"Siirry uusimpiin viesteihin",
		"Uusimmat viestit",
		"Discord ei vastaa",
		"Kohdistus on yhä tekstikentässä, näppäintä ei lähetetty",
		"Discord App Access: asennus epäonnistui, tiedosto on kansiossa {path}",
		"Discord: avaa kuudes palvelin",
		"Discord: mykistä mikrofoni tai ääni ja ilmoita uusi tila",
		"Discord: avaa nykyisen kohteen pikavalikko",
		"Discord ei ole etualalla, valikkoa ei avattu",
		"Discord: ota selaustila käyttöön tai pois käytöstä Discordissa",
		"Selaustila käytössä Discordissa",
		"Selaustila pois käytöstä Discordissa, Discordin oma näppäimistöselaus",
		"Käytä &selaustilaa uudessa Discord-sovelluksessa",
		"Tarkista &päivitykset GitHubista automaattisesti",
		"Discord App Access -esiversio {new} on saatavilla (asennettu: {old}).\nEsiversioita on testattu vähemmän, ja niissä voi olla enemmän virheitä kuin vakaissa versioissa.\nLadataanko ja asennetaanko se nyt?",
		"Tarjoa myös &esiversiot (testiversiot)",
		"Etsi &vakaa versio",
		"E&tsi esiversio",
		"Tällä elementillä ei ole valikkoa",
		"Elementti ei ole enää sivulla",
		"Discord App Access {version} on jo asennettu, ota se käyttöön käynnistämällä NVDA uudelleen",
		"Discord App Access päivitetään Lisäosakaupasta",
		"Tämä komento on uutta Discord-sovellusta varten",
		"Uusia viestejä: {count}",
		"Täällä ei ole viestejä",
		"Vanhempaa viestiä ei ole ladattu",
		"Kukaan ei kirjoita",
		"Discord: ota uusien viestien automaattinen lukeminen käyttöön tai poista se käytöstä",
		"Uudet viestit luetaan automaattisesti",
		"Uusia viestejä ei lueta automaattisesti",
		"Discord: lue viimeinen viesti, sitten edelliset, siirtymättä",
		"Discord: lue seuraava viesti viimeiseen asti, siirtymättä",
		"Discord: ilmoita, kuka kirjoittaa",
		"&Lue avoimen kanavan uudet viestit automaattisesti",
		"&Ilmoita, kuka kirjoittaa avoimessa keskustelussa",
	],
	"sv": [
		"Meny, tryck på pilen igen",
		"{name}, undermeny",
		"Discord: gå tillbaka till det senaste menyalternativet",
		"Ingen meny att gå tillbaka till",
		"Discord: skriv en rapport om det aktuella elementet och menyn",
		"Discord-rapporten misslyckades",
		"Discord-rapporten sparad",
		"Discord App Access är uppdaterat ({version})",
		"Discord App Access: kunde inte söka efter uppdateringar",
		"Discord App Access version {new} finns (installerad: {old}).\nLadda ner och installera nu?",
		"Uppdatering av Discord App Access",
		"Laddar ner Discord App Access {version}",
		"Discord App Access: nedladdningen misslyckades",
		"Discord App Access: sök efter uppdateringar på GitHub",
		"Söker efter uppdateringar",
		"{name}, på",
		"{name}, av",
		"Uppdaterad",
		"Discord: lista stavfelen i meddelandefältet",
		"Inte i ett textfält",
		"Windows stavningskontroll är inte tillgänglig",
		"Stavfel: {words}",
		"Inga stavfel",
		"Inga förslag",
		"&Ignorera",
		"&Lägg till i ordlistan",
		"&Discord-meny",
		"Ignorerat: {word}",
		"Tillagt i ordlistan: {word}",
		"Elementet syns inte, menyn öppnades inte",
		"Discord: läs upp ping för röstanslutningen",
		"Ping är inte tillgängligt",
		"Inte ansluten till en röstkanal",
		"Gå till de senaste meddelandena",
		"Senaste meddelandena",
		"Discord svarar inte",
		"Fokus ligger fortfarande i ett textfält, tangenten skickades inte",
		"Discord App Access: installationen misslyckades, filen finns i {path}",
		"Discord: öppna den sjätte servern",
		"Discord: stäng av mikrofonen eller ljudet och läs upp det nya läget",
		"Discord: öppna snabbmenyn för det aktuella elementet",
		"Discord är inte i förgrunden, menyn öppnades inte",
		"Discord: slå på eller av läsläget i Discord",
		"Läsläge på i Discord",
		"Läsläge av i Discord, Discords tangentbordsnavigering",
		"Använd &läsläge i den nya Discord-appen",
		"Sök efter &uppdateringar på GitHub automatiskt",
		"Discord App Access förhandsversion {new} finns (installerad: {old}).\nFörhandsversioner är mindre testade och kan ha fler fel än stabila versioner.\nLadda ner och installera nu?",
		"Erbjud även &förhandsversioner (testversioner)",
		"Sök efter en &stabil version",
		"Sök &efter en förhandsversion",
		"Ingen meny för det här elementet",
		"Elementet finns inte längre på sidan",
		"Discord App Access {version} är redan installerat, starta om NVDA för att använda det",
		"Discord App Access uppdateras av tilläggsbutiken Add-on Store",
		"Det här kommandot är för den nya Discord-appen",
		"Nya meddelanden: {count}",
		"Inga meddelanden här",
		"Inget äldre meddelande inläst",
		"Ingen skriver",
		"Discord: slå på eller av automatisk uppläsning av nya meddelanden",
		"Nya meddelanden läses upp automatiskt",
		"Nya meddelanden läses inte upp automatiskt",
		"Discord: läs upp det senaste meddelandet, sedan de tidigare, utan att flytta dig",
		"Discord: läs upp nästa meddelande, fram till det senaste, utan att flytta dig",
		"Discord: säg vem som skriver",
		"Läs upp &nya meddelanden i den öppna kanalen automatiskt",
		"Säg vem som s&kriver i den öppna konversationen",
	],
	"da": [
		"Menu, tryk på pilen igen",
		"{name}, undermenu",
		"Discord: gå tilbage til den sidste menuindstilling",
		"Ingen menu at gå tilbage til",
		"Discord: skriv en rapport om det aktuelle element og menuen",
		"Discord-rapporten mislykkedes",
		"Discord-rapport gemt",
		"Discord App Access er opdateret ({version})",
		"Discord App Access: kunne ikke søge efter opdateringer",
		"Discord App Access version {new} er tilgængelig (installeret: {old}).\nHent og installer nu?",
		"Opdatering af Discord App Access",
		"Henter Discord App Access {version}",
		"Discord App Access: download mislykkedes",
		"Discord App Access: søg efter opdateringer på GitHub",
		"Søger efter opdateringer",
		"{name}, til",
		"{name}, fra",
		"Opdateret",
		"Discord: vis stavefejlene i beskedfeltet",
		"Ikke i et tekstfelt",
		"Windows' stavekontrol er ikke tilgængelig",
		"Stavefejl: {words}",
		"Ingen stavefejl",
		"Ingen forslag",
		"&Ignorer",
		"&Tilføj til ordbogen",
		"&Discord-menu",
		"Ignoreret: {word}",
		"Tilføjet til ordbogen: {word}",
		"Elementet er ikke synligt, menuen blev ikke åbnet",
		"Discord: oplys ping for stemmeforbindelsen",
		"Ping ikke tilgængelig",
		"Ikke forbundet til en talekanal",
		"Gå til de seneste beskeder",
		"Seneste beskeder",
		"Discord svarer ikke",
		"Fokus er stadig i et tekstfelt, tasten blev ikke sendt",
		"Discord App Access: installationen mislykkedes, filen findes i {path}",
		"Discord: åbn den sjette server",
		"Discord: slå mikrofonen eller lyden fra, og oplys den nye tilstand",
		"Discord: åbn genvejsmenuen for det aktuelle element",
		"Discord er ikke i forgrunden, menuen blev ikke åbnet",
		"Discord: slå gennemsynstilstand til eller fra i Discord",
		"Gennemsynstilstand til i Discord",
		"Gennemsynstilstand fra i Discord, Discords tastaturnavigation",
		"Brug &gennemsynstilstand i den nye Discord-app",
		"Søg automatisk efter &opdateringer på GitHub",
		"Discord App Access prøveversion {new} er tilgængelig (installeret: {old}).\nPrøveversioner er mindre testede og kan have flere fejl end stabile versioner.\nHent og installer nu?",
		"Tilbyd også &prøveversioner (testversioner)",
		"Søg efter en &stabil version",
		"Søg &efter en prøveversion",
		"Ingen menu til dette element",
		"Elementet er ikke længere på siden",
		"Discord App Access {version} er allerede installeret, genstart NVDA for at bruge det",
		"Discord App Access opdateres af Add-on Store",
		"Denne kommando er til den nye Discord-app",
		"Nye beskeder: {count}",
		"Ingen beskeder her",
		"Ingen ældre besked indlæst",
		"Ingen skriver",
		"Discord: slå automatisk oplæsning af nye beskeder til eller fra",
		"Nye beskeder læses op automatisk",
		"Nye beskeder læses ikke op automatisk",
		"Discord: læs den seneste besked op, derefter de forrige, uden at flytte dig",
		"Discord: læs den næste besked op, frem til den seneste, uden at flytte dig",
		"Discord: sig, hvem der skriver",
		"&Læs nye beskeder i den åbne kanal op automatisk",
		"Sig, hvem der s&kriver i den åbne samtale",
	],
	"nb_NO": [
		"Meny, trykk på pilen igjen",
		"{name}, undermeny",
		"Discord: gå tilbake til det siste menyvalget",
		"Ingen meny å gå tilbake til",
		"Discord: skriv en rapport om gjeldende element og meny",
		"Discord-rapporten mislyktes",
		"Discord-rapport lagret",
		"Discord App Access er oppdatert ({version})",
		"Discord App Access: kunne ikke se etter oppdateringer",
		"Discord App Access versjon {new} er tilgjengelig (installert: {old}).\nLaste ned og installere nå?",
		"Oppdatering av Discord App Access",
		"Laster ned Discord App Access {version}",
		"Discord App Access: nedlastingen mislyktes",
		"Discord App Access: se etter oppdateringer på GitHub",
		"Ser etter oppdateringer",
		"{name}, på",
		"{name}, av",
		"Oppdatert",
		"Discord: list opp stavefeilene i meldingsfeltet",
		"Ikke i et tekstfelt",
		"Windows' stavekontroll er ikke tilgjengelig",
		"Stavefeil: {words}",
		"Ingen stavefeil",
		"Ingen forslag",
		"&Ignorer",
		"&Legg til i ordboken",
		"&Discord-meny",
		"Ignorert: {word}",
		"Lagt til i ordboken: {word}",
		"Elementet er ikke synlig, menyen ble ikke åpnet",
		"Discord: les opp ping for taleforbindelsen",
		"Ping ikke tilgjengelig",
		"Ikke koblet til en talekanal",
		"Gå til de nyeste meldingene",
		"Nyeste meldinger",
		"Discord svarer ikke",
		"Fokus er fortsatt i et tekstfelt, tasten ble ikke sendt",
		"Discord App Access: installasjonen mislyktes, filen ligger i {path}",
		"Discord: åpne den sjette serveren",
		"Discord: slå av mikrofonen eller lyden, og les opp den nye tilstanden",
		"Discord: åpne hurtigmenyen for det gjeldende elementet",
		"Discord er ikke i forgrunnen, menyen ble ikke åpnet",
		"Discord: slå nettmodus på eller av i Discord",
		"Nettmodus på i Discord",
		"Nettmodus av i Discord, tastaturnavigasjon i Discord",
		"Bruk &nettmodus i den nye Discord-appen",
		"Se etter &oppdateringer på GitHub automatisk",
		"Discord App Access forhåndsversjon {new} er tilgjengelig (installert: {old}).\nForhåndsversjoner er mindre testet og kan ha flere feil enn stabile versjoner.\nLaste ned og installere nå?",
		"Tilby også &forhåndsversjoner (testversjoner)",
		"Se etter en &stabil versjon",
		"Se &etter en forhåndsversjon",
		"Ingen meny for dette elementet",
		"Elementet er ikke lenger på siden",
		"Discord App Access {version} er allerede installert, start NVDA på nytt for å bruke det",
		"Discord App Access oppdateres av Add-on Store",
		"Denne kommandoen er for den nye Discord-appen",
		"Nye meldinger: {count}",
		"Ingen meldinger her",
		"Ingen eldre melding lastet inn",
		"Ingen skriver",
		"Discord: slå automatisk opplesing av nye meldinger på eller av",
		"Nye meldinger leses opp automatisk",
		"Nye meldinger leses ikke opp automatisk",
		"Discord: les opp den siste meldingen, deretter de forrige, uten å flytte deg",
		"Discord: les opp neste melding, frem til den siste, uten å flytte deg",
		"Discord: si hvem som skriver",
		"&Les opp nye meldinger i den åpne kanalen automatisk",
		"Si hvem som s&kriver i den åpne samtalen",
	],
	"hr": [
		"Izbornik, ponovno pritisnite strelicu",
		"{name}, podizbornik",
		"Discord: povratak na posljednju opciju izbornika",
		"Nema izbornika za povratak",
		"Discord: zapiši izvještaj o trenutnom elementu i izborniku",
		"Izvještaj Discorda nije zapisan",
		"Izvještaj Discorda spremljen",
		"Discord App Access je ažuran ({version})",
		"Discord App Access: nije moguće provjeriti ažuriranja",
		"Dostupna je verzija {new} dodatka Discord App Access (instalirana: {old}).\nPreuzeti i instalirati sada?",
		"Ažuriranje Discord App Access",
		"Preuzimanje Discord App Access {version}",
		"Discord App Access: preuzimanje nije uspjelo",
		"Discord App Access: provjeri ažuriranja na GitHubu",
		"Provjera ažuriranja",
		"{name}, uključeno",
		"{name}, isključeno",
		"Osvježeno",
		"Discord: navedi pravopisne pogreške u polju poruke",
		"Nije u tekstualnom polju",
		"Windowsova provjera pravopisa nije dostupna",
		"Pravopisne pogreške: {words}",
		"Nema pravopisnih pogrešaka",
		"Nema prijedloga",
		"&Zanemari",
		"&Dodaj u rječnik",
		"&Izbornik Discorda",
		"Zanemareno: {word}",
		"Dodano u rječnik: {word}",
		"Element nije vidljiv, izbornik nije otvoren",
		"Discord: izgovori ping glasovne veze",
		"Ping nije dostupan",
		"Niste spojeni na glasovni kanal",
		"Idi na najnovije poruke",
		"Najnovije poruke",
		"Discord ne odgovara",
		"Fokus je još u tekstualnom polju, tipka nije poslana",
		"Discord App Access: instalacija nije uspjela, datoteka je u {path}",
		"Discord: otvori šesti poslužitelj",
		"Discord: utišaj mikrofon ili zvuk, zatim izgovori novo stanje",
		"Discord: otvori kontekstni izbornik trenutnog elementa",
		"Discord nije u prvom planu, izbornik nije otvoren",
		"Discord: uključi ili isključi modus pregleda u aplikaciji Discord",
		"Modus pregleda uključen u aplikaciji Discord",
		"Modus pregleda isključen u aplikaciji Discord, Discordova navigacija tipkovnicom",
		"Koristi &modus pregleda u novoj aplikaciji Discord",
		"Automatski provjeri &ažuriranja na GitHubu",
		"Dostupna je probna verzija {new} dodatka Discord App Access (instalirana: {old}).\nProbne verzije manje su testirane i mogu imati više grešaka od stabilnih verzija.\nPreuzeti i instalirati sada?",
		"Nudi i &probne verzije (testne verzije)",
		"Potraži &stabilnu verziju",
		"Potraži probnu &verziju",
		"Nema izbornika za ovaj element",
		"Element više nije na stranici",
		"Discord App Access {version} već je instaliran, ponovno pokrenite NVDA za korištenje",
		"Discord App Access ažurira trgovina Add-on Store",
		"Ova je naredba za novu aplikaciju Discord",
		"Nove poruke: {count}",
		"Ovdje nema poruka",
		"Nema učitane starije poruke",
		"Nitko ne piše",
		"Discord: uključi ili isključi automatsko čitanje novih poruka",
		"Nove poruke čitaju se automatski",
		"Nove poruke ne čitaju se automatski",
		"Discord: pročitaj zadnju poruku, zatim prethodne, bez pomicanja",
		"Discord: pročitaj sljedeću poruku, do zadnje, bez pomicanja",
		"Discord: izgovori tko piše",
		"Automatski čitaj &nove poruke otvorenog kanala",
		"&Izgovori tko piše u otvorenom razgovoru",
	],
	"lt": [
		"Meniu, dar kartą paspauskite rodyklę",
		"{name}, pomeniu",
		"Discord: grįžti į paskutinę meniu parinktį",
		"Nėra meniu, į kurį grįžti",
		"Discord: įrašyti ataskaitą apie dabartinį elementą ir meniu",
		"Nepavyko įrašyti Discord ataskaitos",
		"Discord ataskaita įrašyta",
		"Discord App Access yra naujausias ({version})",
		"Discord App Access: nepavyko patikrinti naujinimų",
		"Yra Discord App Access {new} versija (įdiegta: {old}).\nAtsisiųsti ir įdiegti dabar?",
		"Discord App Access naujinimas",
		"Atsisiunčiamas Discord App Access {version}",
		"Discord App Access: atsisiųsti nepavyko",
		"Discord App Access: tikrinti naujinimus GitHub",
		"Tikrinami naujinimai",
		"{name}, įjungta",
		"{name}, išjungta",
		"Atnaujinta",
		"Discord: išvardyti žinutės lauko rašybos klaidas",
		"Ne teksto lauke",
		"Windows rašybos tikrintuvas nepasiekiamas",
		"Rašybos klaidos: {words}",
		"Rašybos klaidų nėra",
		"Pasiūlymų nėra",
		"&Ignoruoti",
		"&Pridėti į žodyną",
		"&Discord meniu",
		"Ignoruota: {word}",
		"Pridėta į žodyną: {word}",
		"Elementas nematomas, meniu neatidarytas",
		"Discord: pranešti balso ryšio ping",
		"Ping nepasiekiamas",
		"Neprisijungta prie balso kanalo",
		"Eiti į naujausias žinutes",
		"Naujausios žinutės",
		"Discord neatsako",
		"Fokusas vis dar teksto lauke, klavišas nesiųstas",
		"Discord App Access: diegimas nepavyko, failas yra {path}",
		"Discord: atidaryti šeštąjį serverį",
		"Discord: nutildyti mikrofoną ar garsą, tada pranešti naują būseną",
		"Discord: atidaryti dabartinio elemento kontekstinį meniu",
		"Discord nėra pirmame plane, meniu neatidarytas",
		"Discord: įjungti arba išjungti naršymo veikseną Discord programoje",
		"Naršymo veiksena įjungta Discord programoje",
		"Naršymo veiksena išjungta Discord programoje, Discord naršymas klaviatūra",
		"Naudoti &naršymo veikseną naujoje Discord programoje",
		"Automatiškai &tikrinti naujinimus GitHub",
		"Yra Discord App Access išankstinė {new} versija (įdiegta: {old}).\nIšankstinės versijos yra mažiau išbandytos ir gali turėti daugiau klaidų nei stabilios versijos.\nAtsisiųsti ir įdiegti dabar?",
		"Siūlyti ir &išankstines versijas (bandomąsias versijas)",
		"Ieškoti &stabilios versijos",
		"Ieškoti išankstinės &versijos",
		"Šiam elementui meniu nėra",
		"Elemento puslapyje nebėra",
		"Discord App Access {version} jau įdiegtas, kad juo naudotumėtės, paleiskite NVDA iš naujo",
		"Discord App Access atnaujina priedų parduotuvė Add-on Store",
		"Ši komanda skirta naujajai Discord programai",
		"Naujų žinučių: {count}",
		"Čia nėra žinučių",
		"Senesnių žinučių neįkelta",
		"Niekas nerašo",
		"Discord: įjungti arba išjungti automatinį naujų žinučių skaitymą",
		"Naujos žinutės skaitomos automatiškai",
		"Naujos žinutės neskaitomos automatiškai",
		"Discord: perskaityti paskutinę žinutę, paskui ankstesnes, nepajudant iš vietos",
		"Discord: perskaityti kitą žinutę, iki paskutinės, nepajudant iš vietos",
		"Discord: pranešti, kas rašo",
		"&Automatiškai skaityti naujas atidaryto kanalo žinutes",
		"&Pranešti, kas rašo atidarytame pokalbyje",
	],
	"el": [
		"Μενού, πατήστε ξανά το βέλος",
		"{name}, υπομενού",
		"Discord: επιστροφή στην τελευταία επιλογή του μενού",
		"Δεν υπάρχει μενού για επιστροφή",
		"Discord: εγγραφή αναφοράς για το τρέχον στοιχείο και μενού",
		"Η αναφορά του Discord απέτυχε",
		"Η αναφορά του Discord αποθηκεύτηκε",
		"Το Discord App Access είναι ενημερωμένο ({version})",
		"Discord App Access: δεν ήταν δυνατός ο έλεγχος για ενημερώσεις",
		"Η έκδοση {new} του Discord App Access είναι διαθέσιμη (εγκατεστημένη: {old}).\nΛήψη και εγκατάσταση τώρα;",
		"Ενημέρωση Discord App Access",
		"Λήψη του Discord App Access {version}",
		"Discord App Access: η λήψη απέτυχε",
		"Discord App Access: έλεγχος για ενημερώσεις στο GitHub",
		"Έλεγχος για ενημερώσεις",
		"{name}, ενεργό",
		"{name}, ανενεργό",
		"Ανανεώθηκε",
		"Discord: καταχώριση των ορθογραφικών λαθών του πεδίου μηνύματος",
		"Όχι σε πεδίο κειμένου",
		"Ο ορθογραφικός έλεγχος των Windows δεν είναι διαθέσιμος",
		"Ορθογραφικά λάθη: {words}",
		"Κανένα ορθογραφικό λάθος",
		"Καμία πρόταση",
		"&Παράβλεψη",
		"Προσθήκη στο &λεξικό",
		"Μενού &Discord",
		"Παραβλέφθηκε: {word}",
		"Προστέθηκε στο λεξικό: {word}",
		"Το στοιχείο δεν είναι ορατό, το μενού δεν άνοιξε",
		"Discord: ανακοίνωση του ping της φωνητικής σύνδεσης",
		"Το ping δεν είναι διαθέσιμο",
		"Δεν είστε συνδεδεμένοι σε φωνητικό κανάλι",
		"Μετάβαση στα πρόσφατα μηνύματα",
		"Πρόσφατα μηνύματα",
		"Το Discord δεν αποκρίνεται",
		"Η εστίαση βρίσκεται ακόμη σε πεδίο κειμένου, το πλήκτρο δεν στάλθηκε",
		"Discord App Access: η εγκατάσταση απέτυχε, το αρχείο βρίσκεται στο {path}",
		"Discord: άνοιγμα του έκτου διακομιστή",
		"Discord: σίγαση μικροφώνου ή ήχου και ανακοίνωση της νέας κατάστασης",
		"Discord: άνοιγμα του μενού περιβάλλοντος του τρέχοντος στοιχείου",
		"Το Discord δεν βρίσκεται σε πρώτο πλάνο, το μενού δεν άνοιξε",
		"Discord: ενεργοποίηση ή απενεργοποίηση της λειτουργίας περιήγησης στο Discord",
		"Λειτουργία περιήγησης ενεργή στο Discord",
		"Λειτουργία περιήγησης ανενεργή στο Discord, πλοήγηση με πληκτρολόγιο του Discord",
		"Χρήση &λειτουργίας περιήγησης στη νέα εφαρμογή Discord",
		"Αυτόματος έλεγχος για &ενημερώσεις στο GitHub",
		"Η προ-έκδοση {new} του Discord App Access είναι διαθέσιμη (εγκατεστημένη: {old}).\nΟι προ-εκδόσεις έχουν δοκιμαστεί λιγότερο και μπορεί να έχουν περισσότερα σφάλματα από τις σταθερές εκδόσεις.\nΛήψη και εγκατάσταση τώρα;",
		"Προσφορά και &προ-εκδόσεων (δοκιμαστικές εκδόσεις)",
		"Αναζήτηση &σταθερής έκδοσης",
		"&Αναζήτηση προ-έκδοσης",
		"Δεν υπάρχει μενού για αυτό το στοιχείο",
		"Το στοιχείο δεν υπάρχει πλέον στη σελίδα",
		"Το Discord App Access {version} είναι ήδη εγκατεστημένο, επανεκκινήστε το NVDA για να το χρησιμοποιήσετε",
		"Το Discord App Access ενημερώνεται από το Add-on Store",
		"Αυτή η εντολή είναι για τη νέα εφαρμογή Discord",
		"Νέα μηνύματα: {count}",
		"Δεν υπάρχουν μηνύματα εδώ",
		"Δεν έχει φορτωθεί παλαιότερο μήνυμα",
		"Δεν γράφει κανείς",
		"Discord: ενεργοποίηση ή απενεργοποίηση της αυτόματης ανάγνωσης νέων μηνυμάτων",
		"Τα νέα μηνύματα διαβάζονται αυτόματα",
		"Τα νέα μηνύματα δεν διαβάζονται αυτόματα",
		"Discord: ανάγνωση του τελευταίου μηνύματος και μετά των προηγούμενων, χωρίς μετακίνηση",
		"Discord: ανάγνωση του επόμενου μηνύματος, μέχρι το τελευταίο, χωρίς μετακίνηση",
		"Discord: ανακοίνωση του ποιος γράφει",
		"Αυτόματη ανάγνωση των &νέων μηνυμάτων του ανοιχτού καναλιού",
		"Ανακοίνωση του ποιος &γράφει στην ανοιχτή συνομιλία",
	],
	"bg": [
		"Меню, натиснете стрелката отново",
		"{name}, подменю",
		"Discord: връщане към последната опция от менюто",
		"Няма меню, към което да се върнете",
		"Discord: запис на отчет за текущия елемент и меню",
		"Неуспешен запис на отчет за Discord",
		"Отчетът за Discord е записан",
		"Discord App Access е актуален ({version})",
		"Discord App Access: не може да се провери за обновления",
		"Налична е версия {new} на Discord App Access (инсталирана: {old}).\nДа се изтегли и инсталира ли сега?",
		"Обновяване на Discord App Access",
		"Изтегляне на Discord App Access {version}",
		"Discord App Access: неуспешно изтегляне",
		"Discord App Access: проверка за обновления в GitHub",
		"Проверка за обновления",
		"{name}, включено",
		"{name}, изключено",
		"Обновено",
		"Discord: изброяване на правописните грешки в полето за съобщение",
		"Не е в текстово поле",
		"Проверката на правописа на Windows не е налична",
		"Правописни грешки: {words}",
		"Няма правописни грешки",
		"Няма предложения",
		"&Пропусни",
		"&Добави в речника",
		"&Меню на Discord",
		"Пропуснато: {word}",
		"Добавено в речника: {word}",
		"Елементът не е видим, менюто не е отворено",
		"Discord: съобщава пинга на гласовата връзка",
		"Пингът не е наличен",
		"Не сте свързани с гласов канал",
		"Към последните съобщения",
		"Последни съобщения",
		"Discord не отговаря",
		"Фокусът все още е в текстово поле, клавишът не е изпратен",
		"Discord App Access: инсталирането не успя, файлът е в {path}",
		"Discord: отваря шестия сървър",
		"Discord: изключва микрофона или звука и съобщава новото състояние",
		"Discord: отваря контекстното меню на текущия елемент",
		"Discord не е на преден план, менюто не е отворено",
		"Discord: включва или изключва режима на разглеждане в Discord",
		"Режим на разглеждане включен в Discord",
		"Режим на разглеждане изключен в Discord, навигация с клавиатурата на Discord",
		"Използване на &режима на разглеждане в новото приложение Discord",
		"Автоматична проверка за &актуализации в GitHub",
		"Налична е предварителна версия {new} на Discord App Access (инсталирана: {old}).\nПредварителните версии са по-малко тествани и може да имат повече грешки от стабилните.\nДа се изтегли и инсталира ли сега?",
		"Предлагане и на &предварителни версии (тестови версии)",
		"Търсене на &стабилна версия",
		"Търсене на предварителна &версия",
		"Няма меню за този елемент",
		"Елементът вече не е на страницата",
		"Discord App Access {version} вече е инсталиран, рестартирайте NVDA, за да го използвате",
		"Discord App Access се актуализира от Магазина за добавки",
		"Тази команда е за новото приложение Discord",
		"Нови съобщения: {count}",
		"Тук няма съобщения",
		"Няма заредено по-старо съобщение",
		"Никой не пише",
		"Discord: включва или изключва автоматичното четене на новите съобщения",
		"Новите съобщения се четат автоматично",
		"Новите съобщения не се четат автоматично",
		"Discord: прочита последното съобщение, после предишните, без преместване",
		"Discord: прочита следващото съобщение, до последното, без преместване",
		"Discord: съобщава кой пише",
		"Автоматично &четене на новите съобщения в отворения канал",
		"Съобщаване &кой пише в отворения разговор",
	],
	"ja": [
		"メニュー、矢印キーをもう一度押してください",
		"{name}、サブメニュー",
		"Discord: 最後のメニュー項目に戻る",
		"戻るメニューがありません",
		"Discord: 現在の要素とメニューのレポートを書き込む",
		"Discord のレポートを書き込めませんでした",
		"Discord のレポートを保存しました",
		"Discord App Access は最新です ({version})",
		"Discord App Access: 更新を確認できませんでした",
		"Discord App Access のバージョン {new} が利用可能です (インストール済み: {old})。\n今すぐダウンロードしてインストールしますか?",
		"Discord App Access の更新",
		"Discord App Access {version} をダウンロードしています",
		"Discord App Access: ダウンロードに失敗しました",
		"Discord App Access: GitHub で更新を確認",
		"更新を確認しています",
		"{name}、オン",
		"{name}、オフ",
		"更新しました",
		"Discord: メッセージ欄のスペルミスを一覧表示",
		"テキスト欄ではありません",
		"Windows のスペルチェックを利用できません",
		"スペルミス: {words}",
		"スペルミスはありません",
		"候補はありません",
		"無視(&I)",
		"辞書に追加(&A)",
		"Discord メニュー(&D)",
		"無視しました: {word}",
		"辞書に追加しました: {word}",
		"要素が表示されていないため、メニューを開けませんでした",
		"Discord: ボイス接続のPingを読み上げる",
		"Pingを取得できません",
		"ボイスチャンネルに接続していません",
		"最新のメッセージへ移動",
		"最新のメッセージ",
		"Discordが応答していません",
		"フォーカスがまだテキスト入力欄にあるため、キーを送信しませんでした",
		"Discord App Access: インストールに失敗しました。ファイルは {path} にあります",
		"Discord: 6番目のサーバーを開く",
		"Discord: マイクまたはサウンドをミュートし、新しい状態を読み上げる",
		"Discord: 現在の項目のコンテキストメニューを開く",
		"Discord が前面にないため、メニューを開けませんでした",
		"Discord: Discord のブラウズモードのオン/オフを切り替える",
		"Discord のブラウズモードオン",
		"Discord のブラウズモードオフ、Discord のキーボード操作",
		"Discord の新しいアプリでブラウズモードを使う(&B)",
		"GitHub でアップデートを自動的に確認する(&U)",
		"Discord App Access のプレリリース版 {new} が利用可能です (インストール済み: {old})。\nプレリリース版は十分にテストされておらず、安定版よりも不具合が多い可能性があります。\n今すぐダウンロードしてインストールしますか?",
		"プレリリース版 (テスト版) も提案する(&P)",
		"安定版を確認する(&S)",
		"プレリリース版を確認する(&R)",
		"この要素にはメニューがありません",
		"この要素はもうページにありません",
		"Discord App Access {version} はすでにインストールされています。使うには NVDA を再起動してください",
		"Discord App Access はアドオンストアで更新されます",
		"このコマンドは Discord の新しいアプリ用です",
		"新しいメッセージ: {count}",
		"ここにはメッセージがありません",
		"これより古いメッセージは読み込まれていません",
		"入力中の人はいません",
		"Discord: 新しいメッセージの自動読み上げのオン/オフを切り替える",
		"新しいメッセージを自動的に読み上げます",
		"新しいメッセージを自動的に読み上げません",
		"Discord: 位置を変えずに、最後のメッセージ、続いてその前のメッセージを読み上げる",
		"Discord: 位置を変えずに、最後のメッセージまで次のメッセージを読み上げる",
		"Discord: 入力中の人を知らせる",
		"開いているチャンネルの新しいメッセージを自動的に読み上げる(&N)",
		"開いている会話で入力中の人を知らせる(&T)",
	],
	"ko": [
		"메뉴, 화살표를 다시 누르세요",
		"{name}, 하위 메뉴",
		"Discord: 마지막 메뉴 항목으로 돌아가기",
		"돌아갈 메뉴가 없습니다",
		"Discord: 현재 요소와 메뉴에 대한 보고서 작성",
		"Discord 보고서를 작성하지 못했습니다",
		"Discord 보고서를 저장했습니다",
		"Discord App Access가 최신 버전입니다 ({version})",
		"Discord App Access: 업데이트를 확인할 수 없습니다",
		"Discord App Access {new} 버전을 사용할 수 있습니다 (설치됨: {old}).\n지금 다운로드하여 설치할까요?",
		"Discord App Access 업데이트",
		"Discord App Access {version} 다운로드 중",
		"Discord App Access: 다운로드 실패",
		"Discord App Access: GitHub에서 업데이트 확인",
		"업데이트 확인 중",
		"{name}, 켜짐",
		"{name}, 꺼짐",
		"새로 고침됨",
		"Discord: 메시지 입력란의 맞춤법 오류 목록 보기",
		"텍스트 입력란이 아닙니다",
		"Windows 맞춤법 검사기를 사용할 수 없습니다",
		"맞춤법 오류: {words}",
		"맞춤법 오류 없음",
		"추천 항목 없음",
		"무시(&I)",
		"사전에 추가(&A)",
		"Discord 메뉴(&D)",
		"무시함: {word}",
		"사전에 추가함: {word}",
		"요소가 보이지 않아 메뉴를 열지 않았습니다",
		"Discord: 음성 연결 핑 알리기",
		"핑을 사용할 수 없음",
		"음성 채널에 연결되어 있지 않음",
		"최근 메시지로 이동",
		"최근 메시지",
		"Discord가 응답하지 않음",
		"포커스가 아직 텍스트 입력란에 있어 키를 보내지 않음",
		"Discord App Access: 설치 실패, 파일 위치: {path}",
		"Discord: 여섯 번째 서버 열기",
		"Discord: 마이크 또는 소리를 끈 다음 새 상태 알리기",
		"Discord: 현재 항목의 상황에 맞는 메뉴 열기",
		"Discord가 맨 앞에 있지 않아 메뉴를 열지 않았습니다",
		"Discord: Discord에서 브라우즈 모드 켜기 또는 끄기",
		"Discord 브라우즈 모드 켜짐",
		"Discord 브라우즈 모드 꺼짐, Discord 키보드 탐색",
		"새 Discord 앱에서 브라우즈 모드 사용(&B)",
		"GitHub에서 업데이트 자동 확인(&U)",
		"Discord App Access {new} 시험판을 사용할 수 있습니다 (설치됨: {old}).\n시험판은 충분히 테스트되지 않아 안정 버전보다 오류가 더 많을 수 있습니다.\n지금 다운로드하여 설치할까요?",
		"시험판(테스트 버전)도 제공(&P)",
		"안정 버전 확인(&S)",
		"시험판 확인(&R)",
		"이 요소에는 메뉴가 없습니다",
		"요소가 더 이상 페이지에 없습니다",
		"Discord App Access {version}이(가) 이미 설치되어 있습니다. 사용하려면 NVDA를 다시 시작하세요",
		"Discord App Access는 추가기능 스토어에서 업데이트됩니다",
		"이 명령은 새 Discord 앱용입니다",
		"새 메시지: {count}",
		"여기에는 메시지가 없음",
		"더 오래된 메시지가 로드되지 않음",
		"입력 중인 사람 없음",
		"Discord: 새 메시지 자동 읽기 켜기 또는 끄기",
		"새 메시지를 자동으로 읽음",
		"새 메시지를 자동으로 읽지 않음",
		"Discord: 위치를 옮기지 않고 마지막 메시지, 그다음 이전 메시지 읽기",
		"Discord: 위치를 옮기지 않고 마지막 메시지까지 다음 메시지 읽기",
		"Discord: 입력 중인 사람 알리기",
		"열린 채널의 새 메시지 자동으로 읽기(&N)",
		"열린 대화에서 입력 중인 사람 알리기(&T)",
	],
	"zh_CN": [
		"菜单，请再按一次方向键",
		"{name}，子菜单",
		"Discord：返回上一个菜单项",
		"没有可返回的菜单",
		"Discord：写入当前元素和菜单的报告",
		"无法写入 Discord 报告",
		"已保存 Discord 报告",
		"Discord App Access 已是最新版本（{version}）",
		"Discord App Access：无法检查更新",
		"Discord App Access {new} 版本可用（已安装：{old}）。\n现在下载并安装吗？",
		"Discord App Access 更新",
		"正在下载 Discord App Access {version}",
		"Discord App Access：下载失败",
		"Discord App Access：在 GitHub 上检查更新",
		"正在检查更新",
		"{name}，开",
		"{name}，关",
		"已刷新",
		"Discord：列出消息输入框中的拼写错误",
		"不在文本框中",
		"Windows 拼写检查器不可用",
		"拼写错误：{words}",
		"没有拼写错误",
		"没有建议",
		"忽略(&I)",
		"添加到词典(&A)",
		"Discord 菜单(&D)",
		"已忽略：{word}",
		"已添加到词典：{word}",
		"元素不可见，未打开菜单",
		"Discord：报告语音连接的延迟",
		"延迟不可用",
		"未连接到语音频道",
		"跳转到最新消息",
		"最新消息",
		"Discord 无响应",
		"焦点仍在文本输入框中，按键未发送",
		"Discord App Access：安装失败，文件位于 {path}",
		"Discord：打开第六个服务器",
		"Discord：将麦克风或声音静音，然后报告新状态",
		"Discord：打开当前元素的上下文菜单",
		"Discord 不在前台，未打开菜单",
		"Discord：开启或关闭 Discord 中的浏览模式",
		"Discord 中的浏览模式已开启",
		"Discord 中的浏览模式已关闭，使用 Discord 键盘导航",
		"在 Discord 新应用中使用浏览模式(&B)",
		"自动在 GitHub 上检查更新(&U)",
		"Discord App Access {new} 预发布版本可用（已安装：{old}）。\n预发布版本测试不够充分，可能比稳定版本有更多错误。\n现在下载并安装吗？",
		"同时提供预发布版本（测试版）(&P)",
		"检查稳定版本(&S)",
		"检查预发布版本(&R)",
		"此元素没有菜单",
		"该元素已不在页面中",
		"Discord App Access {version} 已安装，重新启动 NVDA 即可使用",
		"Discord App Access 由 Add-on Store 更新",
		"此命令用于 Discord 新应用",
		"新消息：{count}",
		"这里没有消息",
		"没有加载更早的消息",
		"没有人正在输入",
		"Discord：打开或关闭新消息的自动朗读",
		"自动朗读新消息",
		"不自动朗读新消息",
		"Discord：不移动位置，朗读最后一条消息，然后朗读之前的消息",
		"Discord：不移动位置，朗读下一条消息，直到最后一条",
		"Discord：报告谁正在输入",
		"自动朗读已打开频道的新消息(&N)",
		"报告已打开对话中谁正在输入(&T)",
	],
	"zh_TW": [
		"選單，請再按一次方向鍵",
		"{name}，子選單",
		"Discord：返回上一個選單項目",
		"沒有可返回的選單",
		"Discord：寫入目前元素和選單的報告",
		"無法寫入 Discord 報告",
		"已儲存 Discord 報告",
		"Discord App Access 已是最新版本（{version}）",
		"Discord App Access：無法檢查更新",
		"Discord App Access {new} 版本可用（已安裝：{old}）。\n現在下載並安裝嗎？",
		"Discord App Access 更新",
		"正在下載 Discord App Access {version}",
		"Discord App Access：下載失敗",
		"Discord App Access：在 GitHub 上檢查更新",
		"正在檢查更新",
		"{name}，開",
		"{name}，關",
		"已重新整理",
		"Discord：列出訊息輸入框中的拼字錯誤",
		"不在文字方塊中",
		"Windows 拼字檢查程式無法使用",
		"拼字錯誤：{words}",
		"沒有拼字錯誤",
		"沒有建議",
		"略過(&I)",
		"加入字典(&A)",
		"Discord 功能表(&D)",
		"已略過：{word}",
		"已加入字典：{word}",
		"元素不可見，未開啟選單",
		"Discord：報告語音連線的延遲",
		"延遲無法取得",
		"未連線到語音頻道",
		"跳至最新訊息",
		"最新訊息",
		"Discord 沒有回應",
		"焦點仍在文字輸入框中，按鍵未傳送",
		"Discord App Access：安裝失敗，檔案位於 {path}",
		"Discord：開啟第六個伺服器",
		"Discord：將麥克風或聲音靜音，然後報告新狀態",
		"Discord：開啟目前項目的內容功能表",
		"Discord 不在前景，未開啟選單",
		"Discord：開啟或關閉 Discord 中的瀏覽模式",
		"Discord 中的瀏覽模式已開啟",
		"Discord 中的瀏覽模式已關閉，使用 Discord 鍵盤導覽",
		"在 Discord 新應用程式中使用瀏覽模式(&B)",
		"自動在 GitHub 上檢查更新(&U)",
		"Discord App Access {new} 預先發行版本可用（已安裝：{old}）。\n預先發行版本測試不夠充分，可能比穩定版本有更多錯誤。\n現在下載並安裝嗎？",
		"同時提供預先發行版本（測試版）(&P)",
		"檢查穩定版本(&S)",
		"檢查預先發行版本(&R)",
		"此元素沒有選單",
		"該元素已不在頁面中",
		"Discord App Access {version} 已安裝，重新啟動 NVDA 即可使用",
		"Discord App Access 由 Add-on Store 更新",
		"此指令用於 Discord 新應用程式",
		"新訊息：{count}",
		"這裡沒有訊息",
		"沒有載入更早的訊息",
		"沒有人正在輸入",
		"Discord：開啟或關閉新訊息的自動朗讀",
		"自動朗讀新訊息",
		"不自動朗讀新訊息",
		"Discord：不移動位置，朗讀最後一則訊息，然後朗讀之前的訊息",
		"Discord：不移動位置，朗讀下一則訊息，直到最後一則",
		"Discord：報告誰正在輸入",
		"自動朗讀已開啟頻道的新訊息(&N)",
		"報告已開啟對話中誰正在輸入(&T)",
	],
	"vi": [
		"Menu, hãy nhấn lại phím mũi tên",
		"{name}, menu con",
		"Discord: quay lại tùy chọn menu cuối cùng",
		"Không có menu để quay lại",
		"Discord: ghi báo cáo về phần tử và menu hiện tại",
		"Không ghi được báo cáo Discord",
		"Đã lưu báo cáo Discord",
		"Discord App Access đã là bản mới nhất ({version})",
		"Discord App Access: không thể kiểm tra cập nhật",
		"Đã có phiên bản {new} của Discord App Access (đã cài: {old}).\nTải xuống và cài đặt ngay?",
		"Cập nhật Discord App Access",
		"Đang tải xuống Discord App Access {version}",
		"Discord App Access: tải xuống thất bại",
		"Discord App Access: kiểm tra cập nhật trên GitHub",
		"Đang kiểm tra cập nhật",
		"{name}, bật",
		"{name}, tắt",
		"Đã làm mới",
		"Discord: liệt kê các lỗi chính tả của ô tin nhắn",
		"Không ở trong ô văn bản",
		"Trình kiểm tra chính tả của Windows không khả dụng",
		"Lỗi chính tả: {words}",
		"Không có lỗi chính tả",
		"Không có gợi ý",
		"&Bỏ qua",
		"&Thêm vào từ điển",
		"Menu &Discord",
		"Đã bỏ qua: {word}",
		"Đã thêm vào từ điển: {word}",
		"Phần tử không hiển thị, chưa mở menu",
		"Discord: thông báo ping của kết nối thoại",
		"Không có ping",
		"Chưa kết nối với kênh thoại",
		"Đi đến tin nhắn mới nhất",
		"Tin nhắn mới nhất",
		"Discord không phản hồi",
		"Tiêu điểm vẫn ở trong ô văn bản, phím chưa được gửi",
		"Discord App Access: cài đặt thất bại, tệp nằm trong {path}",
		"Discord: mở máy chủ thứ sáu",
		"Discord: tắt tiếng micrô hoặc âm thanh, rồi thông báo trạng thái mới",
		"Discord: mở menu ngữ cảnh của phần tử hiện tại",
		"Discord không ở phía trước, chưa mở menu",
		"Discord: bật hoặc tắt chế độ duyệt trong Discord",
		"Chế độ duyệt đã bật trong Discord",
		"Chế độ duyệt đã tắt trong Discord, điều hướng bằng bàn phím của Discord",
		"Dùng chế độ &duyệt trong ứng dụng Discord mới",
		"Tự động kiểm tra &cập nhật trên GitHub",
		"Đã có bản phát hành trước {new} của Discord App Access (đã cài: {old}).\nBản phát hành trước ít được kiểm thử hơn và có thể có nhiều lỗi hơn bản ổn định.\nTải xuống và cài đặt ngay?",
		"Đề xuất cả &bản phát hành trước (bản thử nghiệm)",
		"&Kiểm tra bản ổn định",
		"Kiểm tra bản phát hành &trước",
		"Không có menu cho phần tử này",
		"Phần tử không còn trong trang",
		"Discord App Access {version} đã được cài đặt, hãy khởi động lại NVDA để dùng",
		"Discord App Access được Add-on Store cập nhật",
		"Lệnh này dành cho ứng dụng Discord mới",
		"Tin nhắn mới: {count}",
		"Không có tin nhắn ở đây",
		"Chưa tải tin nhắn cũ hơn",
		"Không có ai đang gõ",
		"Discord: bật hoặc tắt tự động đọc tin nhắn mới",
		"Tin nhắn mới được đọc tự động",
		"Tin nhắn mới không được đọc tự động",
		"Discord: đọc tin nhắn cuối cùng, rồi các tin nhắn trước đó, không di chuyển",
		"Discord: đọc tin nhắn tiếp theo, cho đến tin cuối cùng, không di chuyển",
		"Discord: thông báo ai đang gõ",
		"Tự động đọc tin &nhắn mới của kênh đang mở",
		"Thông báo ai đang &gõ trong cuộc trò chuyện đang mở",
	],
	"th": [
		"เมนู กดลูกศรอีกครั้ง",
		"{name}, เมนูย่อย",
		"Discord: กลับไปยังตัวเลือกเมนูล่าสุด",
		"ไม่มีเมนูให้กลับไป",
		"Discord: เขียนรายงานเกี่ยวกับองค์ประกอบและเมนูปัจจุบัน",
		"เขียนรายงาน Discord ไม่สำเร็จ",
		"บันทึกรายงาน Discord แล้ว",
		"Discord App Access เป็นรุ่นล่าสุดแล้ว ({version})",
		"Discord App Access: ไม่สามารถตรวจหาการอัปเดตได้",
		"Discord App Access รุ่น {new} พร้อมใช้งาน (ติดตั้งอยู่: {old})\nดาวน์โหลดและติดตั้งตอนนี้หรือไม่?",
		"อัปเดต Discord App Access",
		"กำลังดาวน์โหลด Discord App Access {version}",
		"Discord App Access: ดาวน์โหลดไม่สำเร็จ",
		"Discord App Access: ตรวจหาการอัปเดตบน GitHub",
		"กำลังตรวจหาการอัปเดต",
		"{name} เปิด",
		"{name} ปิด",
		"รีเฟรชแล้ว",
		"Discord: แสดงรายการคำสะกดผิดของช่องข้อความ",
		"ไม่ได้อยู่ในช่องข้อความ",
		"ตัวตรวจการสะกดของ Windows ไม่พร้อมใช้งาน",
		"คำสะกดผิด: {words}",
		"ไม่มีคำสะกดผิด",
		"ไม่มีคำแนะนำ",
		"ข้าม (&I)",
		"เพิ่มในพจนานุกรม (&A)",
		"เมนู Discord (&D)",
		"ข้ามแล้ว: {word}",
		"เพิ่มในพจนานุกรมแล้ว: {word}",
		"มองไม่เห็นองค์ประกอบ ไม่ได้เปิดเมนู",
		"Discord: แจ้งค่าปิงของการเชื่อมต่อเสียง",
		"ไม่มีค่าปิง",
		"ไม่ได้เชื่อมต่อกับช่องเสียง",
		"ไปที่ข้อความล่าสุด",
		"ข้อความล่าสุด",
		"Discord ไม่ตอบสนอง",
		"โฟกัสยังอยู่ในช่องข้อความ ไม่ได้ส่งปุ่ม",
		"Discord App Access: ติดตั้งไม่สำเร็จ ไฟล์อยู่ที่ {path}",
		"Discord: เปิดเซิร์ฟเวอร์ที่หก",
		"Discord: ปิดเสียงไมโครโฟนหรือเสียงทั้งหมด แล้วแจ้งสถานะใหม่",
		"Discord: เปิดเมนูบริบทของรายการปัจจุบัน",
		"Discord ไม่ได้อยู่ด้านหน้า ไม่ได้เปิดเมนู",
		"Discord: เปิดหรือปิดโหมดการเรียกดูใน Discord",
		"โหมดการเรียกดูเปิดอยู่ใน Discord",
		"โหมดการเรียกดูปิดอยู่ใน Discord ใช้การนำทางด้วยแป้นพิมพ์ของ Discord",
		"ใช้โหมดการเรียกดูในแอป Discord ใหม่(&B)",
		"ตรวจสอบการอัปเดตบน GitHub โดยอัตโนมัติ(&U)",
		"Discord App Access รุ่นก่อนวางจำหน่าย {new} พร้อมใช้งาน (ติดตั้งอยู่: {old})\nรุ่นก่อนวางจำหน่ายผ่านการทดสอบน้อยกว่า และอาจมีข้อบกพร่องมากกว่ารุ่นเสถียร\nดาวน์โหลดและติดตั้งตอนนี้หรือไม่?",
		"เสนอรุ่นก่อนวางจำหน่าย (รุ่นทดสอบ) ด้วย(&P)",
		"ตรวจหารุ่นเสถียร(&S)",
		"ตรวจหารุ่นก่อนวางจำหน่าย(&R)",
		"ไม่มีเมนูสำหรับองค์ประกอบนี้",
		"องค์ประกอบนี้ไม่อยู่ในหน้าแล้ว",
		"ติดตั้ง Discord App Access {version} แล้ว เริ่ม NVDA ใหม่เพื่อใช้งาน",
		"Discord App Access อัปเดตผ่าน Add-on Store",
		"คำสั่งนี้ใช้กับแอป Discord ใหม่",
		"ข้อความใหม่: {count}",
		"ไม่มีข้อความที่นี่",
		"ไม่มีข้อความเก่ากว่านี้ที่โหลดไว้",
		"ไม่มีใครกำลังพิมพ์",
		"Discord: เปิดหรือปิดการอ่านข้อความใหม่อัตโนมัติ",
		"อ่านข้อความใหม่โดยอัตโนมัติ",
		"ไม่อ่านข้อความใหม่โดยอัตโนมัติ",
		"Discord: อ่านข้อความล่าสุด แล้วอ่านข้อความก่อนหน้า โดยไม่ย้ายตำแหน่ง",
		"Discord: อ่านข้อความถัดไปจนถึงข้อความล่าสุด โดยไม่ย้ายตำแหน่ง",
		"Discord: แจ้งว่าใครกำลังพิมพ์",
		"อ่านข้อความใหม่ของช่องที่เปิดอยู่โดยอัตโนมัติ(&N)",
		"แจ้งว่าใครกำลังพิมพ์ในการสนทนาที่เปิดอยู่(&T)",
	],
	"hi": [
		"मेनू, तीर कुंजी फिर से दबाएँ",
		"{name}, उप-मेनू",
		"Discord: अंतिम मेनू विकल्प पर लौटें",
		"लौटने के लिए कोई मेनू नहीं है",
		"Discord: वर्तमान तत्व और मेनू के बारे में रिपोर्ट लिखें",
		"Discord रिपोर्ट नहीं लिखी जा सकी",
		"Discord रिपोर्ट सहेजी गई",
		"Discord App Access नवीनतम है ({version})",
		"Discord App Access: अपडेट की जाँच नहीं हो सकी",
		"Discord App Access का संस्करण {new} उपलब्ध है (स्थापित: {old})।\nक्या अभी डाउनलोड करके स्थापित करें?",
		"Discord App Access अपडेट",
		"Discord App Access {version} डाउनलोड हो रहा है",
		"Discord App Access: डाउनलोड विफल",
		"Discord App Access: GitHub पर अपडेट जाँचें",
		"अपडेट की जाँच हो रही है",
		"{name}, चालू",
		"{name}, बंद",
		"ताज़ा किया गया",
		"Discord: संदेश फ़ील्ड की वर्तनी की त्रुटियों की सूची बनाएँ",
		"टेक्स्ट फ़ील्ड में नहीं हैं",
		"Windows वर्तनी जाँचक उपलब्ध नहीं है",
		"वर्तनी की त्रुटियाँ: {words}",
		"कोई वर्तनी त्रुटि नहीं",
		"कोई सुझाव नहीं",
		"अनदेखा करें (&I)",
		"शब्दकोश में जोड़ें (&A)",
		"Discord मेनू (&D)",
		"अनदेखा किया: {word}",
		"शब्दकोश में जोड़ा गया: {word}",
		"तत्व दिखाई नहीं दे रहा, मेनू नहीं खुला",
		"Discord: वॉइस कनेक्शन का पिंग बताएँ",
		"पिंग उपलब्ध नहीं",
		"किसी वॉइस चैनल से कनेक्ट नहीं",
		"हाल के संदेशों पर जाएँ",
		"हाल के संदेश",
		"Discord जवाब नहीं दे रहा है",
		"फ़ोकस अभी भी टेक्स्ट फ़ील्ड में है, कुंजी नहीं भेजी गई",
		"Discord App Access: इंस्टॉलेशन विफल रहा, फ़ाइल {path} में है",
		"Discord: छठा सर्वर खोलें",
		"Discord: माइक्रोफ़ोन या ध्वनि म्यूट करें, फिर नई स्थिति बताएँ",
		"Discord: वर्तमान तत्व का संदर्भ मेनू खोलें",
		"Discord अग्रभूमि में नहीं है, मेनू नहीं खुला",
		"Discord: Discord में ब्राउज़ मोड चालू या बंद करें",
		"Discord में ब्राउज़ मोड चालू",
		"Discord में ब्राउज़ मोड बंद, Discord का कीबोर्ड नेविगेशन",
		"Discord के नए ऐप में ब्राउज़ मोड का उपयोग करें(&B)",
		"GitHub पर अपडेट अपने आप जाँचें(&U)",
		"Discord App Access का प्री-रिलीज़ संस्करण {new} उपलब्ध है (स्थापित: {old})।\nप्री-रिलीज़ संस्करणों का परीक्षण कम हुआ होता है और उनमें स्थिर संस्करणों से अधिक बग हो सकते हैं।\nक्या अभी डाउनलोड करके स्थापित करें?",
		"प्री-रिलीज़ संस्करण (परीक्षण संस्करण) भी प्रस्तावित करें(&P)",
		"स्थिर संस्करण जाँचें(&S)",
		"प्री-रिलीज़ संस्करण जाँचें(&R)",
		"इस तत्व के लिए कोई मेनू नहीं है",
		"यह तत्व अब पृष्ठ में नहीं है",
		"Discord App Access {version} पहले से इंस्टॉल है, इसका उपयोग करने के लिए NVDA को पुनः आरंभ करें",
		"Discord App Access को Add-on Store अपडेट करता है",
		"यह आदेश Discord के नए ऐप के लिए है",
		"नए संदेश: {count}",
		"यहाँ कोई संदेश नहीं है",
		"इससे पुराना कोई संदेश लोड नहीं है",
		"कोई टाइप नहीं कर रहा है",
		"Discord: नए संदेशों को अपने आप पढ़ना चालू या बंद करें",
		"नए संदेश अपने आप पढ़े जाते हैं",
		"नए संदेश अपने आप नहीं पढ़े जाते",
		"Discord: अपनी जगह से हटे बिना आखिरी संदेश, फिर उससे पहले के संदेश पढ़ें",
		"Discord: अपनी जगह से हटे बिना अगला संदेश, आखिरी संदेश तक पढ़ें",
		"Discord: बताएँ कि कौन टाइप कर रहा है",
		"खुले चैनल के नए संदेश अपने आप पढ़ें(&N)",
		"खुली बातचीत में कौन टाइप कर रहा है, यह बताएँ(&T)",
	],
	"id": [
		"Menu, tekan panah lagi",
		"{name}, submenu",
		"Discord: kembali ke opsi menu terakhir",
		"Tidak ada menu untuk kembali",
		"Discord: tulis laporan tentang elemen dan menu saat ini",
		"Laporan Discord gagal ditulis",
		"Laporan Discord disimpan",
		"Discord App Access sudah terbaru ({version})",
		"Discord App Access: tidak dapat memeriksa pembaruan",
		"Discord App Access versi {new} tersedia (terpasang: {old}).\nUnduh dan pasang sekarang?",
		"Pembaruan Discord App Access",
		"Mengunduh Discord App Access {version}",
		"Discord App Access: unduhan gagal",
		"Discord App Access: periksa pembaruan di GitHub",
		"Memeriksa pembaruan",
		"{name}, aktif",
		"{name}, nonaktif",
		"Diperbarui",
		"Discord: daftar kesalahan ejaan di kolom pesan",
		"Tidak di kolom teks",
		"Pemeriksa ejaan Windows tidak tersedia",
		"Kesalahan ejaan: {words}",
		"Tidak ada kesalahan ejaan",
		"Tidak ada saran",
		"&Abaikan",
		"&Tambahkan ke kamus",
		"Menu &Discord",
		"Diabaikan: {word}",
		"Ditambahkan ke kamus: {word}",
		"Elemen tidak terlihat, menu tidak dibuka",
		"Discord: umumkan ping koneksi suara",
		"Ping tidak tersedia",
		"Tidak terhubung ke kanal suara",
		"Ke pesan terbaru",
		"Pesan terbaru",
		"Discord tidak merespons",
		"Fokus masih di kolom teks, tombol tidak dikirim",
		"Discord App Access: instalasi gagal, berkas ada di {path}",
		"Discord: buka server keenam",
		"Discord: bisukan mikrofon atau suara, lalu umumkan status baru",
		"Discord: buka menu konteks elemen saat ini",
		"Discord tidak di latar depan, menu tidak dibuka",
		"Discord: aktifkan atau nonaktifkan mode jelajah di Discord",
		"Mode jelajah aktif di Discord",
		"Mode jelajah nonaktif di Discord, navigasi keyboard Discord",
		"Gunakan mode &jelajah di aplikasi Discord baru",
		"Periksa &pembaruan di GitHub secara otomatis",
		"Discord App Access versi prarilis {new} tersedia (terpasang: {old}).\nVersi prarilis kurang teruji dan mungkin memiliki lebih banyak bug daripada versi stabil.\nUnduh dan pasang sekarang?",
		"Tawarkan juga &versi prarilis (versi uji coba)",
		"Periksa versi &stabil",
		"Pe&riksa versi prarilis",
		"Tidak ada menu untuk elemen ini",
		"Elemen sudah tidak ada di halaman",
		"Discord App Access {version} sudah terpasang, mulai ulang NVDA untuk menggunakannya",
		"Discord App Access diperbarui oleh Add-on Store",
		"Perintah ini untuk aplikasi Discord baru",
		"Pesan baru: {count}",
		"Tidak ada pesan di sini",
		"Tidak ada pesan lebih lama yang dimuat",
		"Tidak ada yang sedang mengetik",
		"Discord: aktifkan atau nonaktifkan pembacaan otomatis pesan baru",
		"Pesan baru dibacakan secara otomatis",
		"Pesan baru tidak dibacakan secara otomatis",
		"Discord: bacakan pesan terakhir, lalu pesan sebelumnya, tanpa berpindah",
		"Discord: bacakan pesan berikutnya, sampai yang terakhir, tanpa berpindah",
		"Discord: umumkan siapa yang sedang mengetik",
		"&Bacakan otomatis pesan baru di kanal yang terbuka",
		"&Umumkan siapa yang sedang mengetik di percakapan yang terbuka",
	],
}

# Description de l'extension dans le gestionnaire et l'Add-on Store (« en » : manifest.ini de base).
# Elle doit dire exactement ce que fait l'extension, dans chaque langue.
DESCRIPTIONS = {
	"en": """Makes both Discord desktop apps easier to use with NVDA, in every Discord language: the new app written in Rust (Phoenix) and the older app.
- New app (Phoenix): browse mode, as on a web page and in the older app: the arrows read the window, quick navigation keys work (H for each message, D for regions, B, K, E, F...), NVDA+F7 lists the elements, Enter activates, Shift with the arrows selects text.
- New app: the page follows Discord without delay, when you switch channels and when new messages arrive. NVDA says who is typing and, if you wish, reads new messages as they arrive (NVDA+alt+a); NVDA+alt+i reads the last messages again without moving.
- New app: the inbox, settings, Soundboard and screen share are dialogs with the same headings and regions as Discord in a web browser.
- New app: microphone and sound are switches (X key), as in the older app; Ctrl+Shift+M and Ctrl+Shift+D say what changed. Applications key: the menu of the element you are on; the arrows no longer get stuck on menu checkboxes.
- New app: spelling with the Windows spell checker, in your language (this app does not report errors to NVDA): a sound when you type a misspelled word, NVDA+alt+f lists the errors of the field, and the Applications key on a misspelled word offers corrections. In a voice channel, NVDA+alt+p says the ping of the connection.
- Older app: context menus (Applications key on a person, a channel or a message): each option is read in full, and an option that opens a submenu is announced as such.
- Older app: user volume in a menu: left and right arrows adjust it, up and down arrows move to the other options.
- Older app: if Discord drops the focus on the page while a menu is open, the focus goes back to the last option (NVDA+alt+m does it by hand).
- Older app: the server list switches to focus mode by itself: one server per line.
- Both apps: the camera, screen share and activity buttons say what they do.
- New app, NVDA+alt+n: switches at any time between the add-on's browse mode and Discord's own keyboard navigation, where all of Discord's shortcuts reach it.
- NVDA+alt+r: writes an anonymous report on the current element, to help fix a problem.
- Each time NVDA starts and every 3 hours, looks for a new version on GitHub and asks: install now, tomorrow, in 3 days or in 7 days (not when installed from the Add-on Store).
- Works alongside the Discord Message Hotkeys add-on.""",
	"fr": """Rend les deux applications Discord pour ordinateur plus faciles à utiliser avec NVDA, dans toutes les langues de Discord : la nouvelle, écrite en Rust (Phoenix), et l'ancienne.
- Nouvelle application (Phoenix) : mode navigation, comme sur une page web et dans l'ancienne application : les flèches lisent la fenêtre, les touches de navigation rapide marchent (H pour chaque message, D pour les régions, B, K, E, F...), NVDA+F7 liste les éléments, Entrée active, Maj avec les flèches sélectionne du texte.
- Nouvelle application : la page suit Discord sans attendre, au changement de salon et à l'arrivée de nouveaux messages. NVDA dit qui est en train d'écrire et, si vous le voulez, lit les nouveaux messages dès qu'ils arrivent (NVDA+alt+a) ; NVDA+alt+i relit les derniers messages sans bouger.
- Nouvelle application : la boîte de réception, les paramètres, la Soundboard et le partage d'écran sont des boîtes de dialogue avec les mêmes titres et régions que Discord dans un navigateur web.
- Nouvelle application : micro et son sont des interrupteurs (touche X), comme dans l'ancienne ; Ctrl+Maj+M et Ctrl+Maj+D disent ce qui a changé. Touche Applications : le menu de l'élément où l'on se trouve ; les flèches ne restent plus bloquées sur les cases des menus.
- Nouvelle application : orthographe avec le correcteur de Windows, dans votre langue (cette application ne signale pas les fautes à NVDA) : un son quand vous tapez un mot faux, NVDA+alt+f énumère les fautes de la zone, et la touche Applications sur un mot faux propose les corrections. En vocal, NVDA+alt+p dit le ping de la connexion.
- Ancienne application : menus contextuels (touche Applications sur une personne, un salon ou un message) : chaque option est lue en entier, et une option qui ouvre un sous-menu est annoncée comme telle.
- Ancienne application : volume d'un utilisateur dans un menu : gauche et droite le règlent, haut et bas passent aux autres options.
- Ancienne application : si Discord lâche le focus sur la page alors qu'un menu est ouvert, le focus revient sur la dernière option (NVDA+alt+m le fait à la main).
- Ancienne application : la liste des serveurs passe d'elle-même en mode formulaire : un serveur par ligne.
- Les deux applications : les boutons caméra, partage d'écran et activité disent ce qu'ils font.
- Nouvelle application, NVDA+alt+n : passe à tout moment du mode navigation de l'extension à la navigation au clavier propre à Discord, où tous les raccourcis de Discord lui arrivent.
- NVDA+alt+r : écrit un rapport anonyme sur l'élément en cours, pour aider à corriger un problème.
- À chaque démarrage de NVDA et toutes les 3 heures, cherche une nouvelle version sur GitHub et demande : installer maintenant, demain, dans 3 jours ou dans 7 jours (pas si l'extension vient de l'Add-on Store).
- Fonctionne avec l'extension Discord Message Hotkeys.""",
	"de": """Macht beide Discord-Desktop-Apps mit NVDA leichter bedienbar, in jeder Sprache von Discord: die neue, in Rust geschriebene App (Phoenix) und die ältere App.
- Neue App (Phoenix): Lesemodus, wie auf einer Webseite und in der älteren App: die Pfeiltasten lesen das Fenster, die Schnellnavigationstasten funktionieren (H für jede Nachricht, D für Bereiche, B, K, E, F ...), NVDA+F7 listet die Elemente auf, Eingabe aktiviert, Umschalt mit den Pfeiltasten markiert Text.
- Neue App: Die Seite folgt Discord ohne Verzögerung, beim Wechsel des Kanals und wenn neue Nachrichten eintreffen. NVDA sagt, wer gerade schreibt, und liest auf Wunsch neue Nachrichten beim Eintreffen vor (NVDA+alt+a); NVDA+alt+i liest die letzten Nachrichten noch einmal vor, ohne die Position zu ändern.
- Neue App: Posteingang, Einstellungen, Soundboard und Bildschirmübertragung sind Dialoge mit denselben Überschriften und Bereichen wie Discord in einem Webbrowser.
- Neue App: Mikrofon und Ton sind Schalter (Taste X), wie in der älteren App; Strg+Umschalt+M und Strg+Umschalt+D sagen, was sich geändert hat. Kontextmenütaste: das Menü des Elements, auf dem man steht; die Pfeiltasten bleiben nicht mehr an Menü-Kontrollkästchen hängen.
- Neue App: Rechtschreibprüfung mit der Windows-Rechtschreibprüfung, in Ihrer Sprache (diese App meldet Fehler nicht an NVDA): ein Ton, wenn Sie ein falsch geschriebenes Wort tippen, NVDA+alt+f listet die Fehler des Feldes auf, und die Kontextmenütaste auf einem falsch geschriebenen Wort bietet Korrekturen an. In einem Sprachkanal sagt NVDA+alt+p den Ping der Verbindung an.
- Ältere App: Kontextmenüs (Kontextmenütaste auf einer Person, einem Kanal oder einer Nachricht): jede Option wird vollständig vorgelesen, und eine Option, die ein Untermenü öffnet, wird als solche angesagt.
- Ältere App: Benutzerlautstärke in einem Menü: Pfeil links und rechts stellen sie ein, Pfeil hoch und runter wechseln zu den anderen Optionen.
- Ältere App: Wenn Discord den Fokus auf die Seite fallen lässt, während ein Menü offen ist, kehrt der Fokus zur letzten Option zurück (NVDA+Alt+M tut dies von Hand).
- Ältere App: Die Serverliste wechselt von selbst in den Fokusmodus: ein Server pro Zeile.
- Beide Apps: Die Schaltflächen für Kamera, Bildschirmübertragung und Aktivität sagen, was sie tun.
- Neue App, NVDA+Alt+N: wechselt jederzeit zwischen dem Lesemodus der Erweiterung und der eigenen Tastaturnavigation von Discord, bei der alle Tastenkürzel von Discord dort ankommen.
- NVDA+Alt+R: schreibt einen anonymen Bericht über das aktuelle Element, um ein Problem beheben zu helfen.
- Sucht bei jedem Start von NVDA und alle 3 Stunden auf GitHub nach einer neuen Version und fragt: jetzt installieren, morgen, in 3 Tagen oder in 7 Tagen (nicht bei Installation aus dem Add-on-Store).
- Funktioniert zusammen mit der Erweiterung Discord Message Hotkeys.""",
	"es": """Hace que las dos aplicaciones de escritorio de Discord sean más fáciles de usar con NVDA, en todos los idiomas de Discord: la nueva, escrita en Rust (Phoenix), y la antigua.
- Aplicación nueva (Phoenix): modo exploración, como en una página web y en la aplicación antigua: las flechas leen la ventana, funcionan las teclas de navegación rápida (H para cada mensaje, D para las regiones, B, K, E, F...), NVDA+F7 enumera los elementos, Intro activa, Mayús con las flechas selecciona texto.
- Aplicación nueva: la página sigue a Discord sin esperar, al cambiar de canal y cuando llegan mensajes nuevos. NVDA dice quién está escribiendo y, si se desea, lee los mensajes nuevos en cuanto llegan (NVDA+alt+a); NVDA+alt+i vuelve a leer los últimos mensajes sin moverse.
- Aplicación nueva: la bandeja de entrada, los ajustes, la Soundboard y compartir pantalla son cuadros de diálogo con los mismos títulos y regiones que Discord en un navegador web.
- Aplicación nueva: el micrófono y el sonido son interruptores (tecla X), como en la antigua; Ctrl+Mayús+M y Ctrl+Mayús+D dicen lo que ha cambiado. Tecla Aplicaciones: el menú del elemento en el que estás; las flechas ya no se quedan atascadas en las casillas de los menús.
- Aplicación nueva: ortografía con el corrector de Windows, en tu idioma (esta aplicación no comunica los errores a NVDA): un sonido cuando escribes una palabra mal escrita, NVDA+alt+f enumera los errores del campo, y la tecla Aplicaciones sobre una palabra mal escrita ofrece correcciones. En un canal de voz, NVDA+alt+p anuncia el ping de la conexión.
- Aplicación antigua: menús contextuales (tecla Aplicaciones sobre una persona, un canal o un mensaje): cada opción se lee completa, y una opción que abre un submenú se anuncia como tal.
- Aplicación antigua: volumen de un usuario en un menú: las flechas izquierda y derecha lo ajustan, arriba y abajo pasan a las demás opciones.
- Aplicación antigua: si Discord deja el foco en la página mientras un menú está abierto, el foco vuelve a la última opción (NVDA+alt+m lo hace a mano).
- Aplicación antigua: la lista de servidores pasa sola a modo foco: un servidor por línea.
- Las dos aplicaciones: los botones de cámara, compartir pantalla y actividad dicen lo que hacen.
- Aplicación nueva, NVDA+alt+n: cambia en cualquier momento entre el modo exploración del complemento y la navegación con teclado propia de Discord, donde le llegan todos los atajos de Discord.
- NVDA+alt+r: escribe un informe anónimo sobre el elemento actual, para ayudar a corregir un problema.
- Cada vez que se inicia NVDA y cada 3 horas, busca una nueva versión en GitHub y pregunta: instalar ahora, mañana, en 3 días o en 7 días (no si se instaló desde la Tienda de complementos).
- Funciona junto con el complemento Discord Message Hotkeys.""",
	"pt_BR": """Torna os dois aplicativos de desktop do Discord mais fáceis de usar com o NVDA, em todos os idiomas do Discord: o novo, escrito em Rust (Phoenix), e o antigo.
- Aplicativo novo (Phoenix): modo de navegação, como em uma página da web e no aplicativo antigo: as setas leem a janela, as teclas de navegação rápida funcionam (H para cada mensagem, D para as regiões, B, K, E, F...), NVDA+F7 lista os elementos, Enter ativa, Shift com as setas seleciona texto.
- Aplicativo novo: a página acompanha o Discord sem demora, ao trocar de canal e quando chegam novas mensagens. O NVDA diz quem está digitando e, se você quiser, lê as mensagens novas assim que chegam (NVDA+alt+a); NVDA+alt+i relê as últimas mensagens sem sair do lugar.
- Aplicativo novo: a caixa de entrada, as configurações, o Soundboard e o compartilhamento de tela são caixas de diálogo com os mesmos títulos e regiões que o Discord em um navegador da web.
- Aplicativo novo: o microfone e o som são interruptores (tecla X), como no antigo; Ctrl+Shift+M e Ctrl+Shift+D dizem o que mudou. Tecla Aplicações: o menu do elemento em que você está; as setas não ficam mais presas nas caixas de seleção dos menus.
- Aplicativo novo: ortografia com o corretor ortográfico do Windows, no seu idioma (este aplicativo não informa os erros ao NVDA): um som quando você digita uma palavra errada, NVDA+alt+f lista os erros do campo, e a tecla Aplicações sobre uma palavra errada oferece correções. Em um canal de voz, NVDA+alt+p informa o ping da conexão.
- Aplicativo antigo: menus de contexto (tecla Aplicações sobre uma pessoa, um canal ou uma mensagem): cada opção é lida por completo, e uma opção que abre um submenu é anunciada como tal.
- Aplicativo antigo: volume de um usuário em um menu: as setas esquerda e direita o ajustam, para cima e para baixo passam às outras opções.
- Aplicativo antigo: se o Discord largar o foco na página enquanto um menu está aberto, o foco volta à última opção (NVDA+alt+m faz isso manualmente).
- Aplicativo antigo: A lista de servidores passa sozinha para o modo de foco: um servidor por linha.
- Os dois aplicativos: os botões de câmera, compartilhamento de tela e atividade dizem o que fazem.
- Aplicativo novo, NVDA+alt+n: alterna a qualquer momento entre o modo de navegação do complemento e a navegação pelo teclado própria do Discord, onde todos os atalhos do Discord chegam a ele.
- NVDA+alt+r: grava um relatório anônimo sobre o elemento atual, para ajudar a corrigir um problema.
- Sempre que o NVDA inicia e a cada 3 horas, procura uma nova versão no GitHub e pergunta: instalar agora, amanhã, em 3 dias ou em 7 dias (não quando instalado pela Loja de complementos).
- Funciona junto com o complemento Discord Message Hotkeys.""",
	"it": """Rende entrambe le app desktop di Discord più facili da usare con NVDA, in tutte le lingue di Discord: la nuova, scritta in Rust (Phoenix), e quella vecchia.
- App nuova (Phoenix): modalità navigazione, come in una pagina web e nell'app vecchia: le frecce leggono la finestra, i tasti di navigazione rapida funzionano (H per ogni messaggio, D per le regioni, B, K, E, F...), NVDA+F7 elenca gli elementi, Invio attiva, Maiusc con le frecce seleziona il testo.
- App nuova: la pagina segue Discord senza attese, quando si cambia canale e quando arrivano nuovi messaggi. NVDA dice chi sta scrivendo e, se vuoi, legge i nuovi messaggi appena arrivano (NVDA+alt+a); NVDA+alt+i rilegge gli ultimi messaggi senza spostarsi.
- App nuova: la posta in arrivo, le impostazioni, la Soundboard e la condivisione dello schermo sono finestre di dialogo con gli stessi titoli e le stesse regioni di Discord in un browser web.
- App nuova: microfono e audio sono interruttori (tasto X), come nell'app vecchia; Ctrl+Maiusc+M e Ctrl+Maiusc+D dicono cosa è cambiato. Tasto Applicazioni: il menu dell'elemento su cui ci si trova; le frecce non restano più bloccate sulle caselle dei menu.
- App nuova: ortografia con il controllo ortografico di Windows, nella tua lingua (questa app non segnala gli errori a NVDA): un suono quando scrivi una parola sbagliata, NVDA+alt+f elenca gli errori del campo, e il tasto Applicazioni su una parola sbagliata propone le correzioni. In un canale vocale, NVDA+alt+p annuncia il ping della connessione.
- App vecchia: menu contestuali (tasto Applicazioni su una persona, un canale o un messaggio): ogni opzione viene letta per intero, e un'opzione che apre un sottomenu viene annunciata come tale.
- App vecchia: volume di un utente in un menu: le frecce sinistra e destra lo regolano, su e giù passano alle altre opzioni.
- App vecchia: se Discord lascia il focus sulla pagina mentre un menu è aperto, il focus torna all'ultima opzione (NVDA+alt+m lo fa a mano).
- App vecchia: L'elenco dei server passa da solo alla modalità focus: un server per riga.
- Entrambe le app: I pulsanti fotocamera, condivisione schermo e attività dicono cosa fanno.
- App nuova, NVDA+alt+n: passa in qualsiasi momento dalla modalità navigazione del componente aggiuntivo alla navigazione da tastiera propria di Discord, dove gli arrivano tutte le scorciatoie di Discord.
- NVDA+alt+r: scrive un rapporto anonimo sull'elemento corrente, per aiutare a correggere un problema.
- A ogni avvio di NVDA e ogni 3 ore cerca una nuova versione su GitHub e chiede: installa ora, domani, tra 3 giorni o tra 7 giorni (non se installato dallo Store dei componenti aggiuntivi).
- Funziona insieme al componente aggiuntivo Discord Message Hotkeys.""",
	"nl": """Maakt beide Discord-desktopapps gemakkelijker te gebruiken met NVDA, in elke taal van Discord: de nieuwe app, geschreven in Rust (Phoenix), en de oudere app.
- Nieuwe app (Phoenix): browsemodus, zoals op een webpagina en in de oudere app: de pijltjestoetsen lezen het venster, de snelnavigatietoetsen werken (H voor elk bericht, D voor regio's, B, K, E, F...), NVDA+F7 toont de elementen in een lijst, Enter activeert, Shift met de pijltjestoetsen selecteert tekst.
- Nieuwe app: de pagina volgt Discord zonder vertraging, bij het wisselen van kanaal en wanneer er nieuwe berichten binnenkomen. NVDA zegt wie er aan het typen is en leest, als je dat wilt, nieuwe berichten voor zodra ze binnenkomen (NVDA+alt+a); NVDA+alt+i leest de laatste berichten opnieuw voor zonder te verplaatsen.
- Nieuwe app: het postvak, de instellingen, de Soundboard en scherm delen zijn dialoogvensters met dezelfde koppen en regio's als Discord in een webbrowser.
- Nieuwe app: microfoon en geluid zijn schakelaars (toets X), zoals in de oudere app; Ctrl+Shift+M en Ctrl+Shift+D zeggen wat er veranderd is. Toepassingstoets: het menu van het element waarop u staat; de pijltjestoetsen blijven niet meer hangen op selectievakjes in menu's.
- Nieuwe app: spelling met de spellingcontrole van Windows, in uw taal (deze app meldt fouten niet aan NVDA): een geluid wanneer u een verkeerd gespeld woord typt, NVDA+alt+f toont de fouten van het veld in een lijst, en de Toepassingstoets op een verkeerd gespeld woord biedt correcties aan. In een spraakkanaal meldt NVDA+alt+p de ping van de verbinding.
- Oudere app: contextmenu's (Toepassingstoets op een persoon, een kanaal of een bericht): elke optie wordt volledig voorgelezen, en een optie die een submenu opent wordt als zodanig gemeld.
- Oudere app: gebruikersvolume in een menu: pijl links en rechts stellen het in, pijl omhoog en omlaag gaan naar de andere opties.
- Oudere app: als Discord de focus op de pagina laat vallen terwijl een menu open is, gaat de focus terug naar de laatste optie (NVDA+alt+m doet dit met de hand).
- Oudere app: de serverlijst schakelt zelf over naar focusmodus: één server per regel.
- Beide apps: de knoppen voor camera, scherm delen en activiteit zeggen wat ze doen.
- Nieuwe app, NVDA+alt+n: schakelt op elk moment tussen de bladermodus van de add-on en de eigen toetsenbordnavigatie van Discord, waarbij alle sneltoetsen van Discord Discord bereiken.
- NVDA+alt+r: schrijft een anoniem rapport over het huidige element, om een probleem te helpen oplossen.
- Zoekt telkens als NVDA start en om de 3 uur op GitHub naar een nieuwe versie en vraagt: nu installeren, morgen, over 3 dagen of over 7 dagen (niet bij installatie via de Add-on Store).
- Werkt samen met de add-on Discord Message Hotkeys.""",
	"pl": """Ułatwia korzystanie z obu aplikacji Discord na komputerze z NVDA, w każdym języku Discorda: nowej, napisanej w Rust (Phoenix), i starszej.
- Nowa aplikacja (Phoenix): tryb przeglądania, jak na stronie internetowej i w starszej aplikacji: strzałki czytają okno, działają klawisze szybkiej nawigacji (H dla każdej wiadomości, D dla regionów, B, K, E, F...), NVDA+F7 wyświetla listę elementów, Enter aktywuje, Shift ze strzałkami zaznacza tekst.
- Nowa aplikacja: strona nadąża za Discordem bez opóźnienia, przy zmianie kanału i gdy przychodzą nowe wiadomości. NVDA mówi, kto pisze, i na życzenie czyta nowe wiadomości, gdy tylko nadejdą (NVDA+alt+a); NVDA+alt+i ponownie czyta ostatnie wiadomości bez zmiany miejsca.
- Nowa aplikacja: skrzynka odbiorcza, ustawienia, Soundboard i udostępnianie ekranu są oknami dialogowymi z tymi samymi nagłówkami i regionami co Discord w przeglądarce internetowej.
- Nowa aplikacja: mikrofon i dźwięk są przełącznikami (klawisz X), jak w starszej aplikacji; Ctrl+Shift+M i Ctrl+Shift+D mówią, co się zmieniło. Klawisz Aplikacje: menu elementu, na którym jesteś; strzałki nie zacinają się już na polach wyboru w menu.
- Nowa aplikacja: pisownia z użyciem sprawdzania pisowni systemu Windows, w Twoim języku (ta aplikacja nie zgłasza błędów NVDA): dźwięk, gdy wpisujesz błędnie napisane słowo, NVDA+alt+f wyświetla listę błędów pola, a klawisz Aplikacje na błędnym słowie podpowiada poprawki. Na kanale głosowym NVDA+alt+p odczytuje ping połączenia.
- Starsza aplikacja: menu kontekstowe (klawisz Aplikacje na osobie, kanale lub wiadomości): każda opcja jest czytana w całości, a opcja otwierająca podmenu jest tak oznajmiana.
- Starsza aplikacja: głośność użytkownika w menu: strzałki w lewo i w prawo ją zmieniają, w górę i w dół przechodzą do innych opcji.
- Starsza aplikacja: jeśli Discord upuści fokus na stronę, gdy menu jest otwarte, fokus wraca do ostatniej opcji (NVDA+alt+m robi to ręcznie).
- Starsza aplikacja: lista serwerów sama przełącza się w tryb formularza: jeden serwer w wierszu.
- Obie aplikacje: przyciski kamery, udostępniania ekranu i aktywności mówią, co robią.
- Nowa aplikacja, NVDA+alt+n: w dowolnym momencie przełącza między trybem przeglądania dodatku a własną nawigacją klawiaturą aplikacji Discord, w której docierają do niej wszystkie skróty Discorda.
- NVDA+alt+r: zapisuje anonimowy raport o bieżącym elemencie, aby pomóc naprawić problem.
- Przy każdym uruchomieniu NVDA i co 3 godziny sprawdza nową wersję na GitHub i pyta: zainstaluj teraz, jutro, za 3 dni lub za 7 dni (nie gdy zainstalowano z Add-on Store).
- Działa razem z dodatkiem Discord Message Hotkeys.""",
	"ru": """Упрощает работу с обоими настольными приложениями Discord в NVDA, на любом языке Discord: новым, написанным на Rust (Phoenix), и старым.
- Новое приложение (Phoenix): режим обзора, как на веб-странице и в старом приложении: стрелки читают окно, работают клавиши быстрой навигации (H для каждого сообщения, D для областей, B, K, E, F...), NVDA+F7 выводит список элементов, Enter активирует, Shift со стрелками выделяет текст.
- Новое приложение: страница следует за Discord без задержки, при смене канала и при поступлении новых сообщений. NVDA сообщает, кто печатает, и при желании читает новые сообщения сразу, как они приходят (NVDA+alt+a); NVDA+alt+i перечитывает последние сообщения, не перемещаясь.
- Новое приложение: входящие, настройки, Soundboard и демонстрация экрана являются диалогами с теми же заголовками и областями, что и Discord в веб-браузере.
- Новое приложение: микрофон и звук являются переключателями (клавиша X), как в старом приложении; Ctrl+Shift+M и Ctrl+Shift+D сообщают, что изменилось. Клавиша Приложения: меню элемента, на котором вы находитесь; стрелки больше не застревают на флажках в меню.
- Новое приложение: проверка орфографии средствами Windows, на вашем языке (это приложение не сообщает об ошибках NVDA): звук при вводе слова с ошибкой, NVDA+alt+f перечисляет ошибки поля, а клавиша Приложения на слове с ошибкой предлагает исправления. В голосовом канале NVDA+alt+p сообщает пинг соединения.
- Старое приложение: контекстные меню (клавиша Приложения на человеке, канале или сообщении): каждый пункт читается полностью, а пункт, открывающий подменю, объявляется как подменю.
- Старое приложение: громкость пользователя в меню: стрелки влево и вправо её меняют, вверх и вниз переходят к другим пунктам.
- Старое приложение: если Discord сбрасывает фокус на страницу, пока меню открыто, фокус возвращается на последний пункт (NVDA+alt+m делает это вручную).
- Старое приложение: список серверов сам переключается в режим редактирования: один сервер на строку.
- Оба приложения: кнопки камеры, демонстрации экрана и активности говорят, что они делают.
- Новое приложение, NVDA+alt+n: в любой момент переключает между режимом обзора дополнения и собственной навигацией с клавиатуры Discord, при которой до Discord доходят все его сочетания клавиш.
- NVDA+alt+r: записывает анонимный отчёт о текущем элементе, чтобы помочь исправить проблему.
- При каждом запуске NVDA и каждые 3 часа ищет новую версию на GitHub и спрашивает: установить сейчас, завтра, через 3 дня или через 7 дней (не при установке из магазина дополнений).
- Работает вместе с дополнением Discord Message Hotkeys.""",
	"uk": """Полегшує роботу з обома настільними програмами Discord у NVDA, будь-якою мовою Discord: новою, написаною на Rust (Phoenix), і старою.
- Нова програма (Phoenix): режим огляду, як на вебсторінці та в старій програмі: стрілки читають вікно, працюють клавіші швидкої навігації (H для кожного повідомлення, D для областей, B, K, E, F...), NVDA+F7 показує список елементів, Enter активує, Shift зі стрілками виділяє текст.
- Нова програма: сторінка йде за Discord без затримки, при зміні каналу та коли надходять нові повідомлення. NVDA повідомляє, хто пише, і за бажанням читає нові повідомлення, щойно вони надходять (NVDA+alt+a); NVDA+alt+i перечитує останні повідомлення, не переміщуючись.
- Нова програма: вхідні, налаштування, Soundboard і демонстрація екрана є діалогами з тими самими заголовками та областями, що й Discord у вебпереглядачі.
- Нова програма: мікрофон і звук є перемикачами (клавіша X), як у старій програмі; Ctrl+Shift+M і Ctrl+Shift+D повідомляють, що змінилося. Клавіша Програми: меню елемента, на якому ви перебуваєте; стрілки більше не застрягають на прапорцях у меню.
- Нова програма: перевірка правопису засобами Windows, вашою мовою (ця програма не повідомляє про помилки NVDA): звук, коли ви вводите слово з помилкою, NVDA+alt+f перелічує помилки поля, а клавіша Програми на слові з помилкою пропонує виправлення. У голосовому каналі NVDA+alt+p повідомляє пінг з'єднання.
- Стара програма: контекстні меню (клавіша Програми на людині, каналі чи повідомленні): кожен пункт читається повністю, а пункт, що відкриває підменю, оголошується як підменю.
- Стара програма: гучність користувача в меню: стрілки вліво і вправо її змінюють, вгору і вниз переходять до інших пунктів.
- Стара програма: якщо Discord скидає фокус на сторінку, поки меню відкрите, фокус повертається на останній пункт (NVDA+alt+m робить це вручну).
- Стара програма: список серверів сам переходить у режим редагування: один сервер на рядок.
- Обидві програми: кнопки камери, демонстрації екрана й активності кажуть, що вони роблять.
- Нова програма, NVDA+alt+n: у будь-який момент перемикає між режимом огляду додатка та власною навігацією клавіатурою Discord, за якої до Discord доходять усі його комбінації клавіш.
- NVDA+alt+r: записує анонімний звіт про поточний елемент, щоб допомогти виправити проблему.
- Під час кожного запуску NVDA і кожні 3 години шукає нову версію на GitHub і питає: встановити зараз, завтра, через 3 дні чи через 7 днів (не при встановленні з крамниці додатків).
- Працює разом із додатком Discord Message Hotkeys.""",
	"tr": """Her iki Discord masaüstü uygulamasını NVDA ile, Discord'un tüm dillerinde daha kolay kullanılır hale getirir: Rust ile yazılmış yeni uygulama (Phoenix) ve eski uygulama.
- Yeni uygulama (Phoenix): bir web sayfasında ve eski uygulamada olduğu gibi tarama kipi: oklar pencereyi okur, hızlı gezinme tuşları çalışır (her mesaj için H, bölgeler için D, B, K, E, F...), NVDA+F7 öğeleri listeler, Enter etkinleştirir, Shift ile oklar metni seçer.
- Yeni uygulama: sayfa, kanal değiştirdiğinizde ve yeni mesajlar geldiğinde Discord'u gecikmeden izler. NVDA kimin yazdığını söyler ve isterseniz yeni mesajları geldikleri anda okur (NVDA+alt+a); NVDA+alt+i yerinizden ayrılmadan son mesajları yeniden okur.
- Yeni uygulama: gelen kutusu, ayarlar, Soundboard ve ekran paylaşımı, bir web tarayıcısındaki Discord ile aynı başlıklara ve bölgelere sahip iletişim kutularıdır.
- Yeni uygulama: mikrofon ve ses, eski uygulamadaki gibi anahtarlardır (X tuşu); Ctrl+Shift+M ve Ctrl+Shift+D neyin değiştiğini söyler. Uygulama tuşu: üzerinde bulunduğunuz öğenin menüsü; oklar artık menülerdeki onay kutularında takılmaz.
- Yeni uygulama: Windows yazım denetleyicisiyle yazım denetimi, kendi dilinizde (bu uygulama hataları NVDA'ya bildirmez): yanlış yazılmış bir sözcük yazdığınızda bir ses, NVDA+alt+f alandaki hataları listeler ve yanlış yazılmış bir sözcükte Uygulama tuşu düzeltmeler önerir. Bir ses kanalında NVDA+alt+p bağlantının ping değerini söyler.
- Eski uygulama: bağlam menüleri (bir kişi, kanal veya mesaj üzerinde Uygulama tuşu): her seçenek tam olarak okunur ve alt menü açan bir seçenek bu şekilde bildirilir.
- Eski uygulama: bir menüdeki kullanıcı ses düzeyi: sol ve sağ ok ayarlar, yukarı ve aşağı ok diğer seçeneklere geçer.
- Eski uygulama: bir menü açıkken Discord odağı sayfaya bırakırsa, odak son seçeneğe döner (NVDA+alt+m bunu elle yapar).
- Eski uygulama: sunucu listesi kendiliğinden odak kipine geçer: her satırda bir sunucu.
- Her iki uygulama: kamera, ekran paylaşımı ve etkinlik düğmeleri ne yaptıklarını söyler.
- Yeni uygulama, NVDA+alt+n: istediğiniz an eklentinin tarama kipi ile Discord'un kendi klavye gezinmesi arasında geçiş yapar; bu gezinmede Discord'un tüm kısayolları ona ulaşır.
- NVDA+alt+r: bir sorunu düzeltmeye yardım etmek için geçerli öğe hakkında anonim rapor yazar.
- NVDA her başladığında ve 3 saatte bir GitHub'da yeni sürüm arar ve sorar: şimdi yükle, yarın, 3 gün sonra veya 7 gün sonra (Eklenti Mağazası'ndan yüklendiğinde değil).
- Discord Message Hotkeys eklentisiyle birlikte çalışır.""",
	"cs": """Usnadňuje používání obou desktopových aplikací Discord s NVDA, ve všech jazycích Discordu: nové, napsané v Rustu (Phoenix), i staré.
- Nová aplikace (Phoenix): režim prohlížení, jako na webové stránce a ve staré aplikaci: šipky čtou okno, fungují klávesy rychlé navigace (H pro každou zprávu, D pro oblasti, B, K, E, F...), NVDA+F7 vypíše prvky, Enter aktivuje, Shift se šipkami vybírá text.
- Nová aplikace: stránka sleduje Discord bez zpoždění, při změně kanálu i při příchodu nových zpráv. NVDA řekne, kdo píše, a na přání čte nové zprávy, jakmile přijdou (NVDA+alt+a); NVDA+alt+i znovu přečte poslední zprávy bez přesunu.
- Nová aplikace: doručená pošta, nastavení, Soundboard a sdílení obrazovky jsou dialogová okna se stejnými nadpisy a oblastmi jako Discord ve webovém prohlížeči.
- Nová aplikace: mikrofon a zvuk jsou přepínače (klávesa X), jako ve staré aplikaci; Ctrl+Shift+M a Ctrl+Shift+D řeknou, co se změnilo. Klávesa Aplikace: nabídka prvku, na kterém jste; šipky už neváznou na zaškrtávacích polích v nabídkách.
- Nová aplikace: pravopis pomocí kontroly pravopisu systému Windows, ve vašem jazyce (tato aplikace chyby NVDA neohlašuje): zvuk, když napíšete slovo s chybou, NVDA+alt+f vypíše chyby pole a klávesa Aplikace na slově s chybou nabídne opravy. V hlasovém kanálu NVDA+alt+p oznámí ping připojení.
- Stará aplikace: místní nabídky (klávesa Aplikace na osobě, kanálu nebo zprávě): každá položka se přečte celá a položka, která otevírá podnabídku, je tak ohlášena.
- Stará aplikace: hlasitost uživatele v nabídce: šipky vlevo a vpravo ji nastavují, nahoru a dolů přecházejí na další položky.
- Stará aplikace: pokud Discord pustí fokus na stránku, zatímco je nabídka otevřená, fokus se vrátí na poslední položku (NVDA+alt+m to udělá ručně).
- Stará aplikace: seznam serverů se sám přepne do režimu formuláře: jeden server na řádek.
- Obě aplikace: tlačítka kamery, sdílení obrazovky a aktivity říkají, co dělají.
- Nová aplikace, NVDA+alt+n: kdykoli přepíná mezi režimem prohlížení doplňku a vlastní klávesovou navigací aplikace Discord, kde k ní dorazí všechny klávesové zkratky Discordu.
- NVDA+alt+r: zapíše anonymní zprávu o aktuálním prvku, aby pomohla opravit problém.
- Při každém spuštění NVDA a každé 3 hodiny hledá novou verzi na GitHubu a zeptá se: instalovat nyní, zítra, za 3 dny nebo za 7 dní (ne při instalaci z Katalogu doplňků).
- Funguje společně s doplňkem Discord Message Hotkeys.""",
	"hu": """Megkönnyíti mindkét Discord asztali alkalmazás használatát NVDA-val, a Discord minden nyelvén: az új, Rustban írt alkalmazásét (Phoenix) és a régiét.
- Új alkalmazás (Phoenix): böngészőmód, mint egy weboldalon és a régi alkalmazásban: a nyilak olvassák az ablakot, a gyorsnavigációs billentyűk működnek (H minden üzenethez, D a régiókhoz, B, K, E, F...), az NVDA+F7 listázza az elemeket, az Enter aktivál, a Shift a nyilakkal szöveget jelöl ki.
- Új alkalmazás: az oldal késlekedés nélkül követi a Discordot, csatornaváltáskor és új üzenetek érkezésekor. Az NVDA bemondja, hogy ki ír, és kívánságra felolvassa az új üzeneteket, amint megérkeznek (NVDA+alt+a); az NVDA+alt+i helyváltoztatás nélkül újra felolvassa az utolsó üzeneteket.
- Új alkalmazás: a beérkezett üzenetek, a beállítások, a Soundboard és a képernyőmegosztás párbeszédablakok, ugyanazokkal a címsorokkal és régiókkal, mint a Discord egy webböngészőben.
- Új alkalmazás: a mikrofon és a hang kapcsolók (X billentyű), mint a régi alkalmazásban; a Ctrl+Shift+M és a Ctrl+Shift+D megmondja, mi változott. Alkalmazás billentyű: annak az elemnek a menüje, amelyiken áll; a nyilak már nem akadnak el a menük jelölőnégyzetein.
- Új alkalmazás: helyesírás-ellenőrzés a Windows helyesírás-ellenőrzőjével, az Ön nyelvén (ez az alkalmazás nem jelzi a hibákat az NVDA-nak): hang, ha hibásan írt szót gépel, az NVDA+alt+f felsorolja a mező hibáit, a hibás szón az Alkalmazás billentyű pedig javításokat kínál. Hangcsatornában az NVDA+alt+p bemondja a kapcsolat pingjét.
- Régi alkalmazás: helyi menük (Alkalmazás billentyű egy személyen, csatornán vagy üzeneten): minden menüpont teljesen felolvasásra kerül, az almenüt nyitó menüpont pedig almenüként jelenik meg.
- Régi alkalmazás: felhasználó hangereje egy menüben: a bal és jobb nyíl állítja, a fel és le nyíl a többi menüpontra lép.
- Régi alkalmazás: ha a Discord a lapra ejti a fókuszt, miközben egy menü nyitva van, a fókusz visszatér az utolsó menüpontra (NVDA+alt+m kézzel teszi ezt).
- Régi alkalmazás: A szerverlista magától fókusz módba vált: soronként egy szerver.
- Mindkét alkalmazás: A kamera, képernyőmegosztás és tevékenység gombok megmondják, mit csinálnak.
- Új alkalmazás, NVDA+alt+n: bármikor vált a bővítmény böngészőmódja és a Discord saját billentyűzetes navigációja között, ahol a Discord összes billentyűparancsa eljut hozzá.
- NVDA+alt+r: névtelen jelentést ír az aktuális elemről, hogy segítsen egy hiba javításában.
- Az NVDA minden indításakor és 3 óránként új verziót keres a GitHubon, és megkérdezi: telepítés most, holnap, 3 nap múlva vagy 7 nap múlva (nem, ha a Kiegészítőboltból lett telepítve).
- Együttműködik a Discord Message Hotkeys kiegészítővel.""",
	"ro": """Face ambele aplicații desktop Discord mai ușor de folosit cu NVDA, în toate limbile Discord: cea nouă, scrisă în Rust (Phoenix), și cea veche.
- Aplicația nouă (Phoenix): modul de navigare, ca pe o pagină web și în aplicația veche: săgețile citesc fereastra, tastele de navigare rapidă funcționează (H pentru fiecare mesaj, D pentru regiuni, B, K, E, F...), NVDA+F7 listează elementele, Enter activează, Shift cu săgețile selectează textul.
- Aplicația nouă: pagina urmărește Discord fără întârziere, la schimbarea canalului și la sosirea mesajelor noi. NVDA spune cine scrie și, dacă dorești, citește mesajele noi imediat ce sosesc (NVDA+alt+a); NVDA+alt+i recitește ultimele mesaje fără să te muți.
- Aplicația nouă: căsuța de primire, setările, Soundboard și partajarea ecranului sunt casete de dialog cu aceleași titluri și regiuni ca Discord într-un browser web.
- Aplicația nouă: microfonul și sunetul sunt comutatoare (tasta X), ca în aplicația veche; Ctrl+Shift+M și Ctrl+Shift+D spun ce s-a schimbat. Tasta Aplicații: meniul elementului pe care vă aflați; săgețile nu mai rămân blocate pe casetele de selectare din meniuri.
- Aplicația nouă: ortografie cu verificatorul ortografic Windows, în limba dvs. (această aplicație nu raportează greșelile către NVDA): un sunet când tastați un cuvânt greșit, NVDA+alt+f listează greșelile câmpului, iar tasta Aplicații pe un cuvânt greșit oferă corecturi. Într-un canal vocal, NVDA+alt+p anunță ping-ul conexiunii.
- Aplicația veche: meniuri contextuale (tasta Aplicații pe o persoană, un canal sau un mesaj): fiecare opțiune este citită complet, iar o opțiune care deschide un submeniu este anunțată ca atare.
- Aplicația veche: volumul unui utilizator într-un meniu: săgețile stânga și dreapta îl reglează, sus și jos trec la celelalte opțiuni.
- Aplicația veche: dacă Discord lasă focusul pe pagină cât timp un meniu este deschis, focusul revine la ultima opțiune (NVDA+alt+m face asta manual).
- Aplicația veche: lista de servere trece singură în modul focus: un server pe linie.
- Ambele aplicații: butoanele de cameră, partajare ecran și activitate spun ce fac.
- Aplicația nouă, NVDA+alt+n: comută oricând între modul de navigare al extensiei și navigarea de la tastatură proprie Discord, unde ajung la Discord toate comenzile rapide ale acestuia.
- NVDA+alt+r: scrie un raport anonim despre elementul curent, pentru a ajuta la corectarea unei probleme.
- La fiecare pornire a NVDA și la fiecare 3 ore caută o versiune nouă pe GitHub și întreabă: instalează acum, mâine, peste 3 zile sau peste 7 zile (nu când a fost instalat din Magazinul de suplimente).
- Funcționează împreună cu suplimentul Discord Message Hotkeys.""",
	"fi": """Helpottaa kummankin Discordin työpöytäsovelluksen käyttöä NVDA:lla, kaikilla Discordin kielillä: uuden, Rustilla kirjoitetun sovelluksen (Phoenix) ja vanhan.
- Uusi sovellus (Phoenix): selaustila, kuten verkkosivulla ja vanhassa sovelluksessa: nuolet lukevat ikkunaa, pikanavigointinäppäimet toimivat (H jokaiselle viestille, D alueille, B, K, E, F...), NVDA+F7 luettelee elementit, Enter aktivoi, Vaihto nuolten kanssa valitsee tekstiä.
- Uusi sovellus: sivu seuraa Discordia viiveettä, kanavaa vaihdettaessa ja uusien viestien saapuessa. NVDA kertoo, kuka kirjoittaa, ja lukee halutessasi uudet viestit heti niiden saapuessa (NVDA+alt+a); NVDA+alt+i lukee viimeiset viestit uudelleen siirtymättä.
- Uusi sovellus: saapuneet, asetukset, Soundboard ja näytön jako ovat valintaikkunoita, joissa on samat otsikot ja alueet kuin Discordissa verkkoselaimessa.
- Uusi sovellus: mikrofoni ja ääni ovat kytkimiä (X-näppäin), kuten vanhassa sovelluksessa; Ctrl+Vaihto+M ja Ctrl+Vaihto+D kertovat, mikä muuttui. Sovellusnäppäin: sen elementin valikko, jonka kohdalla olet; nuolet eivät enää jää jumiin valikoiden valintaruutuihin.
- Uusi sovellus: oikoluku Windowsin oikolukuohjelmalla, omalla kielelläsi (tämä sovellus ei ilmoita virheitä NVDA:lle): ääni, kun kirjoitat väärin kirjoitetun sanan, NVDA+alt+f luettelee kentän virheet, ja Sovellusnäppäin väärin kirjoitetun sanan kohdalla ehdottaa korjauksia. Puhekanavalla NVDA+alt+p kertoo yhteyden pingin.
- Vanha sovellus: pikavalikot (Sovellusnäppäin henkilön, kanavan tai viestin kohdalla): jokainen vaihtoehto luetaan kokonaan, ja alivalikon avaava vaihtoehto ilmoitetaan alivalikkona.
- Vanha sovellus: käyttäjän äänenvoimakkuus valikossa: vasen ja oikea nuoli säätävät sitä, ylä- ja alanuoli siirtyvät muihin vaihtoehtoihin.
- Vanha sovellus: jos Discord pudottaa kohdistuksen sivulle valikon ollessa auki, kohdistus palaa viimeiseen vaihtoehtoon (NVDA+alt+m tekee sen käsin).
- Vanha sovellus: palvelinluettelo siirtyy itsestään vuorovaikutustilaan: yksi palvelin riviä kohti.
- Molemmat sovellukset: kameran, näytön jaon ja aktiviteetin painikkeet kertovat, mitä ne tekevät.
- Uusi sovellus, NVDA+alt+n: vaihtaa milloin tahansa lisäosan selaustilan ja Discordin oman näppäimistöselauksen välillä, jossa kaikki Discordin pikanäppäimet pääsevät Discordille.
- NVDA+alt+r: kirjoittaa anonyymin raportin nykyisestä elementistä ongelman korjaamisen avuksi.
- Etsii uutta versiota GitHubista aina kun NVDA käynnistyy ja 3 tunnin välein ja kysyy: asenna nyt, huomenna, 3 päivän päästä vai 7 päivän päästä (ei, jos asennettu lisäosakaupasta).
- Toimii yhdessä Discord Message Hotkeys -lisäosan kanssa.""",
	"sv": """Gör båda Discords skrivbordsappar lättare att använda med NVDA, på alla Discords språk: den nya, skriven i Rust (Phoenix), och den äldre.
- Nya appen (Phoenix): läsläge, som på en webbsida och i den äldre appen: pilarna läser fönstret, snabbnavigeringstangenterna fungerar (H för varje meddelande, D för regioner, B, K, E, F...), NVDA+F7 listar elementen, Retur aktiverar, Skift med pilarna markerar text.
- Nya appen: sidan följer Discord utan fördröjning, när du byter kanal och när nya meddelanden kommer. NVDA säger vem som skriver och läser, om du vill, upp nya meddelanden när de kommer (NVDA+alt+a); NVDA+alt+i läser upp de senaste meddelandena igen utan att du flyttar dig.
- Nya appen: inkorgen, inställningarna, Soundboard och skärmdelning är dialogrutor med samma rubriker och regioner som Discord i en webbläsare.
- Nya appen: mikrofon och ljud är omkopplare (tangent X), som i den äldre appen; Ctrl+Skift+M och Ctrl+Skift+D säger vad som ändrats. Programtangenten: menyn för elementet du står på; pilarna fastnar inte längre på kryssrutorna i menyerna.
- Nya appen: stavning med Windows stavningskontroll, på ditt språk (den här appen rapporterar inte fel till NVDA): ett ljud när du skriver ett felstavat ord, NVDA+alt+f listar fältets fel, och Programtangenten på ett felstavat ord erbjuder rättelser. I en röstkanal läser NVDA+alt+p upp anslutningens ping.
- Äldre appen: snabbmenyer (Programtangenten på en person, en kanal eller ett meddelande): varje alternativ läses i sin helhet, och ett alternativ som öppnar en undermeny meddelas som sådant.
- Äldre appen: användarvolym i en meny: vänster- och högerpil justerar den, upp- och nedpil går till de andra alternativen.
- Äldre appen: om Discord släpper fokus på sidan medan en meny är öppen, går fokus tillbaka till det senaste alternativet (NVDA+alt+m gör det för hand).
- Äldre appen: serverlistan går själv över till fokusläge: en server per rad.
- Båda apparna: knapparna för kamera, skärmdelning och aktivitet säger vad de gör.
- Nya appen, NVDA+alt+n: växlar när som helst mellan tilläggets läsläge och Discords egen tangentbordsnavigering, där alla Discords kortkommandon når Discord.
- NVDA+alt+r: skriver en anonym rapport om det aktuella elementet, för att hjälpa till att rätta ett problem.
- Söker varje gång NVDA startar och var tredje timme efter en ny version på GitHub och frågar: installera nu, i morgon, om 3 dagar eller om 7 dagar (inte när tillägget installerats från tilläggsbutiken).
- Fungerar tillsammans med tillägget Discord Message Hotkeys.""",
	"da": """Gør begge Discords skrivebordsapps lettere at bruge med NVDA, på alle Discords sprog: den nye, skrevet i Rust (Phoenix), og den ældre.
- Ny app (Phoenix): gennemsynstilstand, som på en webside og i den ældre app: pilene læser vinduet, de hurtige navigationstaster virker (H for hver besked, D for områder, B, K, E, F...), NVDA+F7 viser elementerne på en liste, Enter aktiverer, Skift med pilene markerer tekst.
- Ny app: siden følger Discord uden forsinkelse, når du skifter kanal, og når nye beskeder kommer. NVDA siger, hvem der skriver, og læser, hvis du ønsker det, nye beskeder op, når de kommer (NVDA+alt+a); NVDA+alt+i læser de seneste beskeder op igen, uden at du flytter dig.
- Ny app: indbakken, indstillingerne, Soundboard og skærmdeling er dialogbokse med de samme overskrifter og områder som Discord i en webbrowser.
- Ny app: mikrofon og lyd er kontakter (tasten X), som i den ældre app; Ctrl+Skift+M og Ctrl+Skift+D siger, hvad der er ændret. Programtasten: menuen for det element, du står på; pilene hænger ikke længere fast på afkrydsningsfelterne i menuerne.
- Ny app: stavning med Windows' stavekontrol, på dit sprog (denne app melder ikke fejl til NVDA): en lyd, når du skriver et forkert stavet ord, NVDA+alt+f viser feltets fejl på en liste, og Programtasten på et forkert stavet ord tilbyder rettelser. I en talekanal oplyser NVDA+alt+p forbindelsens ping.
- Ældre app: genvejsmenuer (Programtasten på en person, en kanal eller en besked): hver indstilling læses helt, og en indstilling, der åbner en undermenu, annonceres som sådan.
- Ældre app: brugerlydstyrke i en menu: venstre og højre pil justerer den, op og ned pil går til de andre indstillinger.
- Ældre app: hvis Discord taber fokus på siden, mens en menu er åben, går fokus tilbage til den sidste indstilling (NVDA+alt+m gør det manuelt).
- Ældre app: serverlisten skifter selv til fokustilstand: én server pr. linje.
- Begge apps: knapperne til kamera, skærmdeling og aktivitet siger, hvad de gør.
- Ny app, NVDA+alt+n: skifter når som helst mellem tilføjelsens gennemsynstilstand og Discords egen tastaturnavigation, hvor alle Discords genvejstaster når frem til Discord.
- NVDA+alt+r: skriver en anonym rapport om det aktuelle element for at hjælpe med at rette et problem.
- Søger, hver gang NVDA starter, og hver tredje time efter en ny version på GitHub og spørger: installer nu, i morgen, om 3 dage eller om 7 dage (ikke når tilføjelsen er installeret fra tilføjelsesbutikken).
- Virker sammen med tilføjelsen Discord Message Hotkeys.""",
	"nb_NO": """Gjør begge Discords skrivebordsapper enklere å bruke med NVDA, på alle Discords språk: den nye, skrevet i Rust (Phoenix), og den eldre.
- Ny app (Phoenix): nettmodus, som på en nettside og i den eldre appen: pilene leser vinduet, hurtignavigasjonstastene fungerer (H for hver melding, D for områder, B, K, E, F...), NVDA+F7 viser elementene i en liste, Enter aktiverer, Skift med pilene merker tekst.
- Ny app: siden følger Discord uten forsinkelse, når du bytter kanal og når nye meldinger kommer. NVDA sier hvem som skriver, og leser, hvis du vil, opp nye meldinger når de kommer (NVDA+alt+a); NVDA+alt+i leser opp de siste meldingene på nytt uten at du flytter deg.
- Ny app: innboksen, innstillingene, Soundboard og skjermdeling er dialogbokser med de samme overskriftene og områdene som Discord i en nettleser.
- Ny app: mikrofon og lyd er brytere (tasten X), som i den eldre appen; Ctrl+Skift+M og Ctrl+Skift+D sier hva som er endret. Programtasten: menyen til elementet du står på; pilene setter seg ikke lenger fast på avmerkingsboksene i menyene.
- Ny app: staving med Windows' stavekontroll, på ditt språk (denne appen melder ikke feil til NVDA): en lyd når du skriver et feilstavet ord, NVDA+alt+f viser feltets feil i en liste, og Programtasten på et feilstavet ord tilbyr rettinger. I en talekanal leser NVDA+alt+p opp pingen for forbindelsen.
- Eldre app: hurtigmenyer (Programtasten på en person, en kanal eller en melding): hvert valg leses i sin helhet, og et valg som åpner en undermeny annonseres som det.
- Eldre app: brukervolum i en meny: venstre og høyre pil justerer det, opp og ned pil går til de andre valgene.
- Eldre app: hvis Discord slipper fokus på siden mens en meny er åpen, går fokus tilbake til det siste valget (NVDA+alt+m gjør det for hånd).
- Eldre app: serverlisten går selv over i fokusmodus: én server per linje.
- Begge appene: knappene for kamera, skjermdeling og aktivitet sier hva de gjør.
- Ny app, NVDA+alt+n: bytter når som helst mellom tilleggets nettmodus og Discords egen tastaturnavigasjon, der alle Discords hurtigtaster når fram til Discord.
- NVDA+alt+r: skriver en anonym rapport om gjeldende element, for å hjelpe til med å rette et problem.
- Ser hver gang NVDA starter, og hver tredje time, etter en ny versjon på GitHub og spør: installer nå, i morgen, om 3 dager eller om 7 dager (ikke når tillegget er installert fra tilleggsbutikken).
- Fungerer sammen med tillegget Discord Message Hotkeys.""",
	"hr": """Olakšava korištenje obiju Discordovih aplikacija za računalo uz NVDA, na svim jezicima Discorda: nove, napisane u Rustu (Phoenix), i starije.
- Nova aplikacija (Phoenix): modus pregleda, kao na web-stranici i u starijoj aplikaciji: strelice čitaju prozor, tipke za brzu navigaciju rade (H za svaku poruku, D za regije, B, K, E, F...), NVDA+F7 navodi elemente, Enter aktivira, Shift sa strelicama označava tekst.
- Nova aplikacija: stranica prati Discord bez odgode, pri promjeni kanala i kad stignu nove poruke. NVDA izgovara tko piše i, ako želite, čita nove poruke čim stignu (NVDA+alt+a); NVDA+alt+i ponovno čita zadnje poruke bez pomicanja.
- Nova aplikacija: pristigla pošta, postavke, Soundboard i dijeljenje zaslona dijaloški su okviri s istim naslovima i regijama kao Discord u web-pregledniku.
- Nova aplikacija: mikrofon i zvuk su prekidači (tipka X), kao u starijoj aplikaciji; Ctrl+Shift+M i Ctrl+Shift+D govore što se promijenilo. Tipka Aplikacije: izbornik elementa na kojem se nalazite; strelice se više ne zaglavljuju na potvrdnim okvirima u izbornicima.
- Nova aplikacija: pravopis uz Windowsovu provjeru pravopisa, na vašem jeziku (ova aplikacija ne prijavljuje pogreške NVDA-u): zvuk kad upišete pogrešno napisanu riječ, NVDA+alt+f navodi pogreške polja, a tipka Aplikacije na pogrešno napisanoj riječi nudi ispravke. U glasovnom kanalu NVDA+alt+p izgovara ping veze.
- Starija aplikacija: kontekstni izbornici (tipka Aplikacije na osobi, kanalu ili poruci): svaka se opcija čita u cijelosti, a opcija koja otvara podizbornik najavljuje se kao takva.
- Starija aplikacija: glasnoća korisnika u izborniku: strelice lijevo i desno je podešavaju, gore i dolje prelaze na druge opcije.
- Starija aplikacija: ako Discord ispusti fokus na stranicu dok je izbornik otvoren, fokus se vraća na posljednju opciju (NVDA+alt+m to radi ručno).
- Starija aplikacija: popis poslužitelja sam prelazi u način fokusa: jedan poslužitelj po retku.
- Obje aplikacije: gumbi za kameru, dijeljenje zaslona i aktivnost govore što rade.
- Nova aplikacija, NVDA+alt+n: u bilo kojem trenutku prebacuje između modusa pregleda dodatka i Discordove vlastite navigacije tipkovnicom, u kojoj do Discorda dolaze sve njegove tipkovne prečace.
- NVDA+alt+r: zapisuje anoniman izvještaj o trenutnom elementu, kako bi pomogao ispraviti problem.
- Pri svakom pokretanju NVDA-a i svaka 3 sata traži novu verziju na GitHubu i pita: instaliraj sada, sutra, za 3 dana ili za 7 dana (ne kada je instaliran iz Trgovine dodataka).
- Radi zajedno s dodatkom Discord Message Hotkeys.""",
	"lt": """Palengvina abiejų Discord kompiuterio programų naudojimą su NVDA, visomis Discord kalbomis: naujos, parašytos Rust (Phoenix), ir senesnės.
- Nauja programa (Phoenix): naršymo veiksena, kaip tinklalapyje ir senesnėje programoje: rodyklės skaito langą, veikia greitosios naršymo klavišai (H kiekvienai žinutei, D sritims, B, K, E, F...), NVDA+F7 išvardija elementus, Enter suaktyvina, Shift su rodyklėmis pažymi tekstą.
- Nauja programa: puslapis seka Discord be uždelsimo, keičiant kanalą ir gavus naujų žinučių. NVDA pasako, kas rašo, ir, jei norite, skaito naujas žinutes, vos joms atėjus (NVDA+alt+a); NVDA+alt+i iš naujo perskaito paskutines žinutes nepajudant iš vietos.
- Nauja programa: gautieji, nustatymai, Soundboard ir ekrano bendrinimas yra dialogo langai su tomis pačiomis antraštėmis ir sritimis kaip Discord interneto naršyklėje.
- Nauja programa: mikrofonas ir garsas yra jungikliai (klavišas X), kaip senesnėje programoje; Ctrl+Shift+M ir Ctrl+Shift+D pasako, kas pasikeitė. Programų klavišas: elemento, kuriame esate, meniu; rodyklės nebstrigsta ties meniu žymės langeliais.
- Nauja programa: rašyba su Windows rašybos tikrintuvu, jūsų kalba (ši programa apie klaidas NVDA nepraneša): garsas, kai įvedate neteisingai parašytą žodį, NVDA+alt+f išvardija lauko klaidas, o Programų klavišas ant neteisingai parašyto žodžio siūlo taisymus. Balso kanale NVDA+alt+p praneša ryšio ping.
- Senesnė programa: kontekstiniai meniu (Programų klavišas ant asmens, kanalo ar žinutės): kiekviena parinktis perskaitoma visa, o parinktis, atverianti pomeniu, taip ir pranešama.
- Senesnė programa: naudotojo garsumas meniu: rodyklės kairėn ir dešinėn jį reguliuoja, aukštyn ir žemyn pereina prie kitų parinkčių.
- Senesnė programa: jei Discord numeta židinį ant puslapio, kol meniu atvertas, židinys grįžta į paskutinę parinktį (NVDA+alt+m tai padaro rankiniu būdu).
- Senesnė programa: serverių sąrašas pats persijungia į formų veikseną: vienas serveris eilutėje.
- Abi programos: kameros, ekrano bendrinimo ir veiklos mygtukai pasako, ką jie daro.
- Nauja programa, NVDA+alt+n: bet kuriuo metu perjungia tarp papildinio naršymo veiksenos ir paties Discord naršymo klaviatūra, kai iki Discord pasiekia visi jo spartieji klavišai.
- NVDA+alt+r: įrašo anoniminę ataskaitą apie dabartinį elementą, kad padėtų ištaisyti problemą.
- Kaskart paleidus NVDA ir kas 3 valandas ieško naujos versijos GitHub ir klausia: įdiegti dabar, rytoj, po 3 dienų ar po 7 dienų (ne, jei įdiegta iš priedų parduotuvės).
- Veikia kartu su priedu Discord Message Hotkeys.""",
	"el": """Κάνει και τις δύο εφαρμογές υπολογιστή του Discord πιο εύχρηστες με το NVDA, σε όλες τις γλώσσες του Discord: τη νέα, γραμμένη σε Rust (Phoenix), και την παλιά.
- Νέα εφαρμογή (Phoenix): λειτουργία περιήγησης, όπως σε μια ιστοσελίδα και στην παλιά εφαρμογή: τα βέλη διαβάζουν το παράθυρο, τα πλήκτρα γρήγορης πλοήγησης λειτουργούν (H για κάθε μήνυμα, D για τις περιοχές, B, K, E, F...), το NVDA+F7 απαριθμεί τα στοιχεία, το Enter ενεργοποιεί, το Shift με τα βέλη επιλέγει κείμενο.
- Νέα εφαρμογή: η σελίδα ακολουθεί το Discord χωρίς καθυστέρηση, όταν αλλάζετε κανάλι και όταν φτάνουν νέα μηνύματα. Το NVDA λέει ποιος γράφει και, αν θέλετε, διαβάζει τα νέα μηνύματα μόλις φτάνουν (NVDA+alt+a)· το NVDA+alt+i διαβάζει ξανά τα τελευταία μηνύματα χωρίς μετακίνηση.
- Νέα εφαρμογή: τα εισερχόμενα, οι ρυθμίσεις, το Soundboard και η κοινή χρήση οθόνης είναι παράθυρα διαλόγου με τις ίδιες επικεφαλίδες και περιοχές με το Discord σε ένα πρόγραμμα περιήγησης.
- Νέα εφαρμογή: το μικρόφωνο και ο ήχος είναι διακόπτες (πλήκτρο X), όπως στην παλιά εφαρμογή· το Ctrl+Shift+M και το Ctrl+Shift+D λένε τι άλλαξε. Πλήκτρο Εφαρμογών: το μενού του στοιχείου όπου βρίσκεστε· τα βέλη δεν κολλούν πια στα πλαίσια ελέγχου των μενού.
- Νέα εφαρμογή: ορθογραφία με τον ορθογραφικό έλεγχο των Windows, στη γλώσσα σας (αυτή η εφαρμογή δεν αναφέρει τα λάθη στο NVDA): ένας ήχος όταν πληκτρολογείτε μια λέξη με λάθος, το NVDA+alt+f απαριθμεί τα λάθη του πεδίου, και το πλήκτρο Εφαρμογών σε μια λέξη με λάθος προτείνει διορθώσεις. Σε φωνητικό κανάλι, το NVDA+alt+p ανακοινώνει το ping της σύνδεσης.
- Παλιά εφαρμογή: μενού περιβάλλοντος (πλήκτρο Εφαρμογών σε ένα άτομο, ένα κανάλι ή ένα μήνυμα): κάθε επιλογή διαβάζεται ολόκληρη, και μια επιλογή που ανοίγει υπομενού ανακοινώνεται ως τέτοια.
- Παλιά εφαρμογή: ένταση χρήστη σε μενού: τα βέλη αριστερά και δεξιά τη ρυθμίζουν, πάνω και κάτω πηγαίνουν στις άλλες επιλογές.
- Παλιά εφαρμογή: αν το Discord αφήσει την εστίαση στη σελίδα ενώ ένα μενού είναι ανοιχτό, η εστίαση επιστρέφει στην τελευταία επιλογή (το NVDA+alt+m το κάνει χειροκίνητα).
- Παλιά εφαρμογή: Η λίστα διακομιστών περνά μόνη της σε λειτουργία εστίασης: ένας διακομιστής ανά γραμμή.
- Και οι δύο εφαρμογές: τα κουμπιά κάμερας, κοινής χρήσης οθόνης και δραστηριότητας λένε τι κάνουν.
- Νέα εφαρμογή, NVDA+alt+n: εναλλάσσει ανά πάσα στιγμή μεταξύ της λειτουργίας περιήγησης της προσθήκης και της δικής του πλοήγησης με πληκτρολόγιο του Discord, όπου φτάνουν σε αυτό όλες οι συντομεύσεις του Discord.
- NVDA+alt+r: γράφει μια ανώνυμη αναφορά για το τρέχον στοιχείο, για να βοηθήσει στη διόρθωση ενός προβλήματος.
- Σε κάθε εκκίνηση του NVDA και κάθε 3 ώρες ψάχνει για νέα έκδοση στο GitHub και ρωτά: εγκατάσταση τώρα, αύριο, σε 3 ημέρες ή σε 7 ημέρες (όχι όταν εγκαταστάθηκε από το Κατάστημα πρόσθετων).
- Λειτουργεί μαζί με το πρόσθετο Discord Message Hotkeys.""",
	"bg": """Улеснява използването на двете настолни приложения на Discord с NVDA, на всички езици на Discord: новото, написано на Rust (Phoenix), и старото.
- Ново приложение (Phoenix): режим на разглеждане, както в уеб страница и в старото приложение: стрелките четат прозореца, клавишите за бърза навигация работят (H за всяко съобщение, D за регионите, B, K, E, F...), NVDA+F7 изброява елементите, Enter активира, Shift със стрелките избира текст.
- Ново приложение: страницата следва Discord без забавяне, при смяна на канала и при пристигане на нови съобщения. NVDA казва кой пише и, ако желаете, чете новите съобщения веднага щом пристигнат (NVDA+alt+a); NVDA+alt+i прочита отново последните съобщения без преместване.
- Ново приложение: входящите, настройките, Soundboard и споделянето на екрана са диалогови прозорци със същите заглавия и региони като Discord в уеб браузър.
- Ново приложение: микрофонът и звукът са превключватели (клавиш X), както в старото приложение; Ctrl+Shift+M и Ctrl+Shift+D казват какво се е променило. Клавиш Приложения: менюто на елемента, на който се намирате; стрелките вече не заседават върху квадратчетата в менютата.
- Ново приложение: правопис с проверката на правописа на Windows, на вашия език (това приложение не съобщава грешките на NVDA): звук, когато въведете дума с грешка, NVDA+alt+f изброява грешките в полето, а клавишът Приложения върху дума с грешка предлага поправки. В гласов канал NVDA+alt+p съобщава пинга на връзката.
- Старо приложение: контекстни менюта (клавиш Приложения върху човек, канал или съобщение): всяка опция се прочита изцяло, а опция, която отваря подменю, се обявява като такава.
- Старо приложение: сила на звука на потребител в меню: стрелките наляво и надясно я настройват, нагоре и надолу преминават към другите опции.
- Старо приложение: ако Discord изпусне фокуса върху страницата, докато меню е отворено, фокусът се връща на последната опция (NVDA+alt+m го прави ръчно).
- Старо приложение: списъкът със сървъри сам минава в режим на фокус: един сървър на ред.
- И двете приложения: бутоните за камера, споделяне на екрана и активност казват какво правят.
- Ново приложение, NVDA+alt+n: превключва по всяко време между режима на разглеждане на добавката и собствената навигация с клавиатурата на Discord, при която до Discord достигат всички негови клавишни комбинации.
- NVDA+alt+r: записва анонимен отчет за текущия елемент, за да помогне за отстраняване на проблем.
- При всяко стартиране на NVDA и на всеки 3 часа търси нова версия в GitHub и пита: инсталиране сега, утре, след 3 дни или след 7 дни (не и при инсталиране от магазина за добавки).
- Работи заедно с добавката Discord Message Hotkeys.""",
	"ja": """NVDA で Discord の 2 つのデスクトップアプリを使いやすくします。Discord のすべての言語で動作します。Rust で書かれた新しいアプリ (Phoenix) と、従来のアプリの両方に対応します。
- 新しいアプリ (Phoenix): Web ページや従来のアプリと同じブラウズモード: 矢印キーでウィンドウを読み、クイックナビゲーションキーが使えます (H でメッセージごと、D でリージョン、B、K、E、F など)。NVDA+F7 で要素を一覧表示し、Enter で実行し、Shift と矢印キーでテキストを選択します。
- 新しいアプリ: ページは、チャンネルを切り替えたときや新しいメッセージが届いたときに、遅れずに Discord に追従します。NVDA は入力中の人を知らせ、希望すれば新しいメッセージを届いたときに読み上げます (NVDA+alt+a)。NVDA+alt+i は位置を変えずに最後のメッセージをもう一度読み上げます。
- 新しいアプリ: 受信トレイ、設定、Soundboard、画面共有は、Web ブラウザーの Discord と同じ見出しとリージョンを持つダイアログです。
- 新しいアプリ: マイクと音声は従来のアプリと同じくスイッチ (X キー) で、Ctrl+Shift+M と Ctrl+Shift+D で変更内容を読み上げます。アプリケーションキー: いま選んでいる要素のメニュー。矢印キーがメニューのチェックボックスで止まることはなくなりました。
- 新しいアプリ: Windows のスペルチェックによるスペル確認、お使いの言語で (このアプリは誤りを NVDA に通知しません): 綴りの誤った単語を入力すると音が鳴り、NVDA+alt+f で入力欄の誤りを一覧表示し、綴りの誤った単語の上でアプリケーションキーを押すと修正候補を表示します。 ボイスチャンネルでは、NVDA+alt+p で接続の Ping を読み上げます。
- 従来のアプリ: コンテキストメニュー (人、チャンネル、メッセージの上でアプリケーションキー): 各項目を最後まで読み上げ、サブメニューを開く項目はサブメニューとして伝えます。
- 従来のアプリ: メニュー内のユーザー音量: 左右の矢印で調整し、上下の矢印でほかの項目に移動します。
- 従来のアプリ: メニューが開いたまま Discord がフォーカスをページに落とした場合、フォーカスは最後の項目に戻ります (NVDA+alt+m で手動でも戻せます)。
- 従来のアプリ: サーバー一覧では自動的にフォーカスモードになり、1 行に 1 つのサーバーが表示されます。
- 両方のアプリ: カメラ、画面共有、アクティビティのボタンが何をするかを読み上げます。
- 新しいアプリ、NVDA+alt+n: アドオンのブラウズモードと、Discord のすべてのショートカットが Discord に届く Discord 独自のキーボード操作を、いつでも切り替えます。
- NVDA+alt+r: 問題の修正に役立つよう、現在の要素の匿名レポートを書き込みます。
- NVDA の起動時と 3 時間ごとに GitHub で新しいバージョンを確認し、今すぐインストール、明日、3 日後、7 日後のどれにするかを尋ねます (アドオンストアからインストールした場合は除く)。
- Discord Message Hotkeys アドオンと一緒に動作します。""",
	"ko": """NVDA로 Discord의 두 데스크톱 앱을 더 쉽게 사용할 수 있게 합니다. Discord의 모든 언어에서 작동하며, Rust로 작성된 새 앱 (Phoenix)과 이전 앱을 모두 지원합니다.
- 새 앱 (Phoenix): 웹 페이지와 이전 앱처럼 브라우즈 모드: 화살표 키로 창을 읽고, 빠른 탐색 키가 작동합니다 (H는 메시지마다, D는 영역, B, K, E, F 등). NVDA+F7은 요소를 목록으로 보여 주고, Enter는 실행하며, Shift와 화살표 키는 텍스트를 선택합니다.
- 새 앱: 채널을 바꿀 때와 새 메시지가 올 때, 페이지가 지연 없이 Discord를 따라갑니다. NVDA가 입력 중인 사람을 말하고, 원하면 새 메시지를 도착하는 즉시 읽습니다(NVDA+alt+a). NVDA+alt+i는 위치를 옮기지 않고 마지막 메시지들을 다시 읽습니다.
- 새 앱: 받은 편지함, 설정, Soundboard, 화면 공유는 웹 브라우저의 Discord와 같은 제목과 영역을 가진 대화 상자입니다.
- 새 앱: 마이크와 소리는 이전 앱처럼 스위치 (X 키)이며, Ctrl+Shift+M과 Ctrl+Shift+D가 바뀐 내용을 알려 줍니다. 애플리케이션 키: 현재 위치한 요소의 메뉴. 화살표 키가 메뉴의 확인란에서 멈추는 일이 더 이상 없습니다.
- 새 앱: Windows 맞춤법 검사기로 사용자의 언어에서 맞춤법 확인 (이 앱은 오류를 NVDA에 알리지 않습니다): 철자가 틀린 단어를 입력하면 소리가 나고, NVDA+alt+f는 입력란의 오류를 목록으로 보여 주며, 철자가 틀린 단어에서 애플리케이션 키를 누르면 수정 제안을 보여 줍니다. 음성 채널에서 NVDA+alt+p는 연결 핑을 알려 줍니다.
- 이전 앱: 컨텍스트 메뉴 (사람, 채널 또는 메시지에서 애플리케이션 키): 각 항목을 끝까지 읽고, 하위 메뉴를 여는 항목은 하위 메뉴로 알립니다.
- 이전 앱: 메뉴의 사용자 볼륨: 왼쪽과 오른쪽 화살표로 조절하고, 위와 아래 화살표로 다른 항목으로 이동합니다.
- 이전 앱: 메뉴가 열린 상태에서 Discord가 포커스를 페이지로 놓치면, 포커스가 마지막 항목으로 돌아갑니다 (NVDA+alt+m으로 직접 할 수도 있습니다).
- 이전 앱: 서버 목록은 자동으로 포커스 모드로 바뀌어 한 줄에 서버 하나씩 표시됩니다.
- 두 앱 모두: 카메라, 화면 공유, 활동 버튼이 무슨 일을 하는지 알려 줍니다.
- 새 앱, NVDA+alt+n: 애드온의 브라우즈 모드와, Discord의 모든 단축키가 Discord에 전달되는 Discord 자체 키보드 탐색을 언제든지 전환합니다.
- NVDA+alt+r: 문제 해결에 도움이 되도록 현재 요소에 대한 익명 보고서를 작성합니다.
- NVDA를 시작할 때마다 그리고 3시간마다 GitHub에서 새 버전을 확인하고 지금 설치, 내일, 3일 후, 7일 후 중에서 묻습니다 (추가기능 스토어에서 설치한 경우 제외).
- Discord Message Hotkeys 추가 기능과 함께 작동합니다.""",
	"zh_CN": """让 Discord 的两个桌面应用都更易于配合 NVDA 使用，支持 Discord 的所有语言：用 Rust 编写的新应用 (Phoenix) 和旧应用。
- 新应用 (Phoenix)：浏览模式，与网页和旧应用相同：方向键朗读窗口，快速导航键可用（H 跳到每条消息，D 跳到区域，B、K、E、F 等），NVDA+F7 列出元素，Enter 激活，Shift 加方向键选择文本。
- 新应用：切换频道和收到新消息时，页面会立即跟随 Discord。NVDA 会说出谁正在输入，并可按您的意愿在新消息到达时朗读（NVDA+alt+a）；NVDA+alt+i 可再次朗读最后几条消息而不移动位置。
- 新应用：收件箱、设置、Soundboard 和屏幕共享都是对话框，标题和区域与网页浏览器中的 Discord 相同。
- 新应用：麦克风和声音与旧应用一样是开关（X 键）；Ctrl+Shift+M 和 Ctrl+Shift+D 会说明发生了什么变化。应用程序键：所在元素的菜单；方向键不再卡在菜单的复选框上。
- 新应用：使用 Windows 拼写检查器检查您所用语言的拼写（此应用不会向 NVDA 报告错误）：输入拼错的单词时会有提示音，NVDA+alt+f 列出输入框中的错误，在拼错的单词上按应用程序键会提供更正建议。 在语音频道中，NVDA+alt+p 报告连接的延迟。
- 旧应用：上下文菜单（在用户、频道或消息上按应用程序键）：完整朗读每个选项，打开子菜单的选项会报告为子菜单。
- 旧应用：菜单中的用户音量：左右方向键调节音量，上下方向键移到其他选项。
- 旧应用：如果菜单打开时 Discord 把焦点丢到页面上，焦点会回到最后一个选项（也可用 NVDA+alt+m 手动返回）。
- 旧应用：服务器列表会自动切换到焦点模式：每行一个服务器。
- 两个应用：摄像头、屏幕共享和活动按钮会说明自己的作用。
- 新应用，NVDA+alt+n：随时在插件的浏览模式与 Discord 自带的键盘导航之间切换，后者会把 Discord 的所有快捷键交给 Discord。
- NVDA+alt+r：写入当前元素的匿名报告，帮助修复问题。
- 每次启动 NVDA 时以及每 3 小时在 GitHub 上检查一次新版本并询问：立即安装、明天、3 天后或 7 天后（从插件商店安装时不检查）。
- 可与 Discord Message Hotkeys 插件同时使用。""",
	"zh_TW": """讓 Discord 的兩個桌面應用程式都更容易搭配 NVDA 使用，支援 Discord 的所有語言：以 Rust 撰寫的新應用程式 (Phoenix) 和舊應用程式。
- 新應用程式 (Phoenix)：瀏覽模式，與網頁和舊應用程式相同：方向鍵朗讀視窗，快速導覽鍵可用（H 跳到每則訊息，D 跳到區域，B、K、E、F 等），NVDA+F7 列出元素，Enter 啟動，Shift 加方向鍵選取文字。
- 新應用程式：切換頻道和收到新訊息時，頁面會立即跟隨 Discord。NVDA 會說出誰正在輸入，並可依您的意願在新訊息到達時朗讀（NVDA+alt+a）；NVDA+alt+i 可再次朗讀最後幾則訊息而不移動位置。
- 新應用程式：收件匣、設定、Soundboard 和螢幕分享都是對話方塊，標題和區域與網頁瀏覽器中的 Discord 相同。
- 新應用程式：麥克風和聲音與舊應用程式一樣是開關（X 鍵）；Ctrl+Shift+M 和 Ctrl+Shift+D 會說明發生了什麼變化。應用程式鍵：所在元素的功能表；方向鍵不再卡在功能表的核取方塊上。
- 新應用程式：使用 Windows 拼字檢查程式檢查您所用語言的拼字（此應用程式不會向 NVDA 回報錯誤）：輸入拼錯的單字時會有提示音，NVDA+alt+f 列出輸入框中的錯誤，在拼錯的單字上按應用程式鍵會提供更正建議。 在語音頻道中，NVDA+alt+p 報告連線的延遲。
- 舊應用程式：快顯功能表（在使用者、頻道或訊息上按應用程式鍵）：完整讀出每個選項，開啟子選單的選項會報讀為子選單。
- 舊應用程式：功能表中的使用者音量：左右方向鍵調整音量，上下方向鍵移到其他選項。
- 舊應用程式：如果功能表開啟時 Discord 把焦點丟到頁面上，焦點會回到最後一個選項（也可用 NVDA+alt+m 手動返回）。
- 舊應用程式：伺服器清單會自動切換到焦點模式：每行一個伺服器。
- 兩個應用程式：攝影機、螢幕分享和活動按鈕會說明自己的作用。
- 新應用程式，NVDA+alt+n：隨時在附加元件的瀏覽模式與 Discord 本身的鍵盤導覽之間切換，後者會把 Discord 的所有快速鍵交給 Discord。
- NVDA+alt+r：寫入目前元素的匿名報告，協助修正問題。
- 每次啟動 NVDA 時以及每 3 小時在 GitHub 上檢查一次新版本並詢問：立即安裝、明天、3 天後或 7 天後（從附加元件商店安裝時不檢查）。
- 可與 Discord Message Hotkeys 附加元件一起使用。""",
	"vi": """Giúp cả hai ứng dụng Discord trên máy tính dễ dùng hơn với NVDA, ở mọi ngôn ngữ của Discord: ứng dụng mới viết bằng Rust (Phoenix) và ứng dụng cũ.
- Ứng dụng mới (Phoenix): chế độ duyệt, như trên trang web và trong ứng dụng cũ: các mũi tên đọc cửa sổ, các phím điều hướng nhanh hoạt động (H cho từng tin nhắn, D cho các vùng, B, K, E, F...), NVDA+F7 liệt kê các phần tử, Enter kích hoạt, Shift cùng các mũi tên chọn văn bản.
- Ứng dụng mới: trang theo kịp Discord không chậm trễ, khi bạn đổi kênh và khi có tin nhắn mới. NVDA cho biết ai đang gõ và, nếu bạn muốn, đọc tin nhắn mới ngay khi chúng đến (NVDA+alt+a); NVDA+alt+i đọc lại các tin nhắn cuối cùng mà không di chuyển.
- Ứng dụng mới: hộp thư đến, cài đặt, Soundboard và chia sẻ màn hình là các hộp thoại có cùng tiêu đề và vùng như Discord trong trình duyệt web.
- Ứng dụng mới: micro và âm thanh là các công tắc (phím X), như trong ứng dụng cũ; Ctrl+Shift+M và Ctrl+Shift+D cho biết điều gì đã thay đổi. Phím Ứng dụng: menu của phần tử bạn đang đứng; các mũi tên không còn bị kẹt ở các hộp kiểm trong menu.
- Ứng dụng mới: chính tả bằng trình kiểm tra chính tả của Windows, theo ngôn ngữ của bạn (ứng dụng này không báo lỗi cho NVDA): có âm thanh khi bạn gõ một từ sai chính tả, NVDA+alt+f liệt kê các lỗi của ô, và phím Ứng dụng trên một từ sai chính tả sẽ đề xuất cách sửa. Trong kênh thoại, NVDA+alt+p đọc ping của kết nối.
- Ứng dụng cũ: menu ngữ cảnh (phím Ứng dụng trên một người, một kênh hoặc một tin nhắn): mỗi tùy chọn được đọc đầy đủ, và tùy chọn mở menu con được thông báo là menu con.
- Ứng dụng cũ: âm lượng người dùng trong menu: mũi tên trái và phải điều chỉnh, mũi tên lên và xuống chuyển sang các tùy chọn khác.
- Ứng dụng cũ: nếu Discord thả tiêu điểm vào trang khi menu đang mở, tiêu điểm sẽ quay lại tùy chọn cuối cùng (NVDA+alt+m làm việc này thủ công).
- Ứng dụng cũ: danh sách máy chủ tự chuyển sang chế độ tương tác: mỗi dòng một máy chủ.
- Cả hai ứng dụng: các nút camera, chia sẻ màn hình và hoạt động cho biết chúng làm gì.
- Ứng dụng mới, NVDA+alt+n: chuyển bất cứ lúc nào giữa chế độ duyệt của tiện ích và điều hướng bằng bàn phím riêng của Discord, nơi mọi phím tắt của Discord đều đến được Discord.
- NVDA+alt+r: ghi báo cáo ẩn danh về phần tử hiện tại, để giúp sửa lỗi.
- Mỗi khi NVDA khởi động và cứ 3 giờ một lần, tìm phiên bản mới trên GitHub và hỏi: cài ngay, ngày mai, sau 3 ngày hoặc sau 7 ngày (không áp dụng khi cài từ Cửa hàng add-on).
- Hoạt động cùng với add-on Discord Message Hotkeys.""",
	"th": """ทำให้แอป Discord บนเดสก์ท็อปทั้งสองแอปใช้งานกับ NVDA ได้ง่ายขึ้น ในทุกภาษาของ Discord: แอปใหม่ที่เขียนด้วย Rust (Phoenix) และแอปเก่า
- แอปใหม่ (Phoenix): โหมดเรียกดู เหมือนในหน้าเว็บและในแอปเก่า: ลูกศรอ่านหน้าต่าง ปุ่มนำทางด่วนใช้งานได้ (H สำหรับแต่ละข้อความ, D สำหรับภูมิภาค, B, K, E, F...) NVDA+F7 แสดงรายการองค์ประกอบ Enter เปิดใช้งาน และ Shift กับลูกศรเลือกข้อความ
- แอปใหม่: หน้าจะติดตาม Discord โดยไม่ล่าช้า เมื่อเปลี่ยนช่องและเมื่อมีข้อความใหม่เข้ามา NVDA บอกว่าใครกำลังพิมพ์ และหากต้องการ จะอ่านข้อความใหม่ทันทีที่เข้ามา (NVDA+alt+a) ส่วน NVDA+alt+i อ่านข้อความล่าสุดซ้ำโดยไม่ย้ายตำแหน่ง
- แอปใหม่: กล่องจดหมายเข้า การตั้งค่า Soundboard และการแชร์หน้าจอเป็นกล่องโต้ตอบที่มีหัวเรื่องและภูมิภาคเหมือนกับ Discord ในเว็บเบราว์เซอร์
- แอปใหม่: ไมโครโฟนและเสียงเป็นสวิตช์ (ปุ่ม X) เหมือนในแอปเก่า Ctrl+Shift+M และ Ctrl+Shift+D บอกว่าอะไรเปลี่ยนไป ปุ่มแอปพลิเคชัน: เมนูขององค์ประกอบที่คุณอยู่ ลูกศรจะไม่ติดอยู่ที่ช่องทำเครื่องหมายในเมนูอีกต่อไป
- แอปใหม่: การสะกดด้วยตัวตรวจการสะกดของ Windows ในภาษาของคุณ (แอปนี้ไม่รายงานข้อผิดพลาดให้ NVDA): มีเสียงเมื่อคุณพิมพ์คำที่สะกดผิด NVDA+alt+f แสดงรายการข้อผิดพลาดของช่อง และปุ่มแอปพลิเคชันบนคำที่สะกดผิดจะเสนอการแก้ไข ในช่องเสียง NVDA+alt+p จะแจ้งค่าปิงของการเชื่อมต่อ
- แอปเก่า: เมนูบริบท (ปุ่มแอปพลิเคชันบนบุคคล ช่อง หรือข้อความ): อ่านแต่ละตัวเลือกครบถ้วน และตัวเลือกที่เปิดเมนูย่อยจะแจ้งว่าเป็นเมนูย่อย
- แอปเก่า: ระดับเสียงของผู้ใช้ในเมนู: ลูกศรซ้ายและขวาใช้ปรับ ลูกศรขึ้นและลงใช้ไปยังตัวเลือกอื่น
- แอปเก่า: หาก Discord ทิ้งโฟกัสไว้ที่หน้าเว็บขณะที่เมนูยังเปิดอยู่ โฟกัสจะกลับไปที่ตัวเลือกล่าสุด (NVDA+alt+m ทำได้ด้วยตนเอง)
- แอปเก่า: รายการเซิร์ฟเวอร์จะเปลี่ยนเป็นโหมดโฟกัสเอง: หนึ่งเซิร์ฟเวอร์ต่อหนึ่งบรรทัด
- ทั้งสองแอป: ปุ่มกล้อง แชร์หน้าจอ และกิจกรรม จะบอกว่าทำอะไร
- แอปใหม่, NVDA+alt+n: สลับได้ทุกเมื่อระหว่างโหมดการเรียกดูของส่วนเสริมกับการนำทางด้วยแป้นพิมพ์ของ Discord เอง ซึ่งแป้นลัดทั้งหมดของ Discord จะส่งถึง Discord
- NVDA+alt+r: เขียนรายงานแบบไม่ระบุตัวตนเกี่ยวกับองค์ประกอบปัจจุบัน เพื่อช่วยแก้ปัญหา
- ทุกครั้งที่ NVDA เริ่มทำงานและทุก 3 ชั่วโมง จะตรวจหารุ่นใหม่บน GitHub และถามว่า ติดตั้งทันที พรุ่งนี้ อีก 3 วัน หรืออีก 7 วัน (ยกเว้นเมื่อติดตั้งจากร้านค้าส่วนเสริม)
- ทำงานร่วมกับส่วนเสริม Discord Message Hotkeys ได้""",
	"hi": """NVDA के साथ Discord के दोनों डेस्कटॉप ऐप को उपयोग में आसान बनाता है, Discord की हर भाषा में: Rust में लिखा नया ऐप (Phoenix) और पुराना ऐप।
- नया ऐप (Phoenix): ब्राउज़ मोड, जैसे वेब पेज पर और पुराने ऐप में: तीर विंडो को पढ़ते हैं, त्वरित नेविगेशन कुंजियाँ काम करती हैं (हर संदेश के लिए H, क्षेत्रों के लिए D, B, K, E, F...), NVDA+F7 तत्वों की सूची दिखाता है, Enter सक्रिय करता है, तीरों के साथ Shift पाठ चुनता है।
- नया ऐप: चैनल बदलने पर और नए संदेश आने पर, पेज बिना देरी के Discord के साथ चलता है। NVDA बताता है कि कौन टाइप कर रहा है और, यदि आप चाहें, नए संदेश आते ही पढ़ता है (NVDA+alt+a); NVDA+alt+i अपनी जगह से हटे बिना आखिरी संदेश फिर से पढ़ता है।
- नया ऐप: इनबॉक्स, सेटिंग, Soundboard और स्क्रीन साझा करना ऐसे संवाद हैं जिनके शीर्षक और क्षेत्र वेब ब्राउज़र में Discord जैसे ही हैं।
- नया ऐप: माइक्रोफ़ोन और ध्वनि पुराने ऐप की तरह स्विच हैं (X कुंजी); Ctrl+Shift+M और Ctrl+Shift+D बताते हैं कि क्या बदला। एप्लिकेशन कुंजी: जिस तत्व पर आप हैं उसका मेनू; तीर अब मेनू के चेकबॉक्स पर अटकते नहीं।
- नया ऐप: Windows वर्तनी जाँचक से आपकी भाषा में वर्तनी की जाँच (यह ऐप त्रुटियाँ NVDA को नहीं बताता): गलत वर्तनी वाला शब्द टाइप करने पर एक ध्वनि, NVDA+alt+f फ़ील्ड की त्रुटियों की सूची बनाता है, और गलत वर्तनी वाले शब्द पर एप्लिकेशन कुंजी सुधार सुझाती है। वॉइस चैनल में NVDA+alt+p कनेक्शन का पिंग बताता है।
- पुराना ऐप: संदर्भ मेनू (किसी व्यक्ति, चैनल या संदेश पर एप्लिकेशन कुंजी): हर विकल्प पूरा पढ़ा जाता है, और उप-मेनू खोलने वाला विकल्प उप-मेनू के रूप में बताया जाता है।
- पुराना ऐप: मेनू में उपयोगकर्ता की आवाज़: बाएँ और दाएँ तीर उसे बदलते हैं, ऊपर और नीचे तीर दूसरे विकल्पों पर जाते हैं।
- पुराना ऐप: अगर मेनू खुला रहते Discord फ़ोकस को पेज पर छोड़ देता है, तो फ़ोकस अंतिम विकल्प पर लौट आता है (NVDA+alt+m यह हाथ से करता है)।
- पुराना ऐप: सर्वर सूची अपने आप फ़ोकस मोड में चली जाती है: हर पंक्ति में एक सर्वर।
- दोनों ऐप: कैमरा, स्क्रीन साझा करने और गतिविधि के बटन बताते हैं कि वे क्या करते हैं।
- नया ऐप, NVDA+alt+n: किसी भी समय एक्सटेंशन के ब्राउज़ मोड और Discord के अपने कीबोर्ड नेविगेशन के बीच बदलता है, जहाँ Discord के सभी शॉर्टकट Discord तक पहुँचते हैं।
- NVDA+alt+r: किसी समस्या को ठीक करने में मदद के लिए वर्तमान तत्व की गुमनाम रिपोर्ट लिखता है।
- हर बार NVDA शुरू होने पर और हर 3 घंटे में GitHub पर नया संस्करण खोजता है और पूछता है: अभी स्थापित करें, कल, 3 दिन बाद या 7 दिन बाद (ऐड-ऑन स्टोर से स्थापित होने पर नहीं)।
- Discord Message Hotkeys ऐड-ऑन के साथ काम करता है।""",
	"id": """Membuat kedua aplikasi desktop Discord lebih mudah digunakan dengan NVDA, dalam semua bahasa Discord: aplikasi baru yang ditulis dengan Rust (Phoenix) dan aplikasi lama.
- Aplikasi baru (Phoenix): mode penjelajahan, seperti di halaman web dan di aplikasi lama: panah membaca jendela, tombol navigasi cepat berfungsi (H untuk setiap pesan, D untuk wilayah, B, K, E, F...), NVDA+F7 mendaftar elemen, Enter mengaktifkan, Shift dengan panah memilih teks.
- Aplikasi baru: halaman mengikuti Discord tanpa jeda, saat berpindah saluran dan saat pesan baru masuk. NVDA mengucapkan siapa yang sedang mengetik dan, jika Anda mau, membacakan pesan baru begitu masuk (NVDA+alt+a); NVDA+alt+i membacakan lagi pesan-pesan terakhir tanpa berpindah.
- Aplikasi baru: kotak masuk, pengaturan, Soundboard, dan berbagi layar adalah dialog dengan judul dan wilayah yang sama seperti Discord di peramban web.
- Aplikasi baru: mikrofon dan suara adalah sakelar (tombol X), seperti di aplikasi lama; Ctrl+Shift+M dan Ctrl+Shift+D menyebutkan apa yang berubah. Tombol Aplikasi: menu elemen tempat Anda berada; panah tidak lagi tersangkut di kotak centang menu.
- Aplikasi baru: ejaan dengan pemeriksa ejaan Windows, dalam bahasa Anda (aplikasi ini tidak melaporkan kesalahan ke NVDA): terdengar suara saat Anda mengetik kata yang salah eja, NVDA+alt+f mendaftar kesalahan di kolom, dan tombol Aplikasi pada kata yang salah eja menawarkan perbaikan. Di kanal suara, NVDA+alt+p mengumumkan ping koneksi.
- Aplikasi lama: menu konteks (tombol Aplikasi pada orang, saluran, atau pesan): setiap opsi dibaca lengkap, dan opsi yang membuka submenu diumumkan sebagai submenu.
- Aplikasi lama: volume pengguna di menu: panah kiri dan kanan mengaturnya, panah atas dan bawah berpindah ke opsi lain.
- Aplikasi lama: jika Discord menjatuhkan fokus ke halaman saat menu terbuka, fokus kembali ke opsi terakhir (NVDA+alt+m melakukannya secara manual).
- Aplikasi lama: daftar server beralih sendiri ke mode fokus: satu server per baris.
- Kedua aplikasi: tombol kamera, berbagi layar, dan aktivitas menyebutkan fungsinya.
- Aplikasi baru, NVDA+alt+n: beralih kapan saja antara mode jelajah pengaya dan navigasi keyboard bawaan Discord, di mana semua pintasan Discord sampai ke Discord.
- NVDA+alt+r: menulis laporan anonim tentang elemen saat ini, untuk membantu memperbaiki masalah.
- Setiap kali NVDA dimulai dan setiap 3 jam mencari versi baru di GitHub dan bertanya: pasang sekarang, besok, dalam 3 hari, atau dalam 7 hari (tidak jika dipasang dari Toko Add-on).
- Bekerja bersama add-on Discord Message Hotkeys.""",
}

# Boutons de la boîte de mise à jour (le & marque la lettre de raccourci). Ajoutés après les phrases ci-dessus.
BOUTONS_SOURCE = ["&Install now", "Remind me in &7 days", "&Tomorrow", "Remind me in &3 days"]
BOUTONS = {
	"fr": ["&Installer maintenant", "Me le rappeler dans &7 jours", "&Demain", "Me le rappeler dans &3 jours"],
	"de": ["Jetzt &installieren", "In &7 Tagen erinnern", "&Morgen", "In &3 Tagen erinnern"],
	"es": ["&Instalar ahora", "Recordármelo en &7 días", "&Mañana", "Recordármelo en &3 días"],
	"pt_BR": ["&Instalar agora", "Lembrar em &7 dias", "A&manhã", "Lembrar em &3 dias"],
	"it": ["&Installa ora", "Ricordamelo tra &7 giorni", "&Domani", "Ricordamelo tra &3 giorni"],
	"nl": ["Nu &installeren", "Herinner me over &7 dagen", "&Morgen", "Herinner me over &3 dagen"],
	"pl": ["&Zainstaluj teraz", "Przypomnij za &7 dni", "&Jutro", "Przypomnij za &3 dni"],
	"ru": ["&Установить сейчас", "Напомнить через &7 дней", "&Завтра", "Напомнить через &3 дня"],
	"uk": ["&Встановити зараз", "Нагадати через &7 днів", "&Завтра", "Нагадати через &3 дні"],
	"tr": ["Şimdi y&ükle", "&7 gün sonra hatırlat", "&Yarın", "&3 gün sonra hatırlat"],
	"cs": ["&Instalovat nyní", "Připomenout za &7 dní", "&Zítra", "Připomenout za &3 dny"],
	"hu": ["&Telepítés most", "Emlékeztessen &7 nap múlva", "&Holnap", "Emlékeztessen &3 nap múlva"],
	"ro": ["&Instalează acum", "Amintește-mi peste &7 zile", "&Mâine", "Amintește-mi peste &3 zile"],
	"fi": ["&Asenna nyt", "Muistuta &7 päivän päästä", "&Huomenna", "Muistuta &3 päivän päästä"],
	"sv": ["&Installera nu", "Påminn mig om &7 dagar", "I &morgon", "Påminn mig om &3 dagar"],
	"da": ["&Installer nu", "Påmind mig om &7 dage", "I &morgen", "Påmind mig om &3 dage"],
	"nb_NO": ["&Installer nå", "Minn meg på om &7 dager", "I &morgen", "Minn meg på om &3 dager"],
	"hr": ["&Instaliraj sada", "Podsjeti me za &7 dana", "&Sutra", "Podsjeti me za &3 dana"],
	"lt": ["Į&diegti dabar", "Priminti po &7 dienų", "&Rytoj", "Priminti po &3 dienų"],
	"el": ["&Εγκατάσταση τώρα", "Υπενθύμιση σε &7 ημέρες", "&Αύριο", "Υπενθύμιση σε &3 ημέρες"],
	"bg": ["&Инсталиране сега", "Напомняне след &7 дни", "&Утре", "Напомняне след &3 дни"],
	"ja": ["今すぐインストール(&I)", "7 日後に通知(&7)", "明日(&T)", "3 日後に通知(&3)"],
	"ko": ["지금 설치(&I)", "7일 후에 알림(&7)", "내일(&T)", "3일 후에 알림(&3)"],
	"zh_CN": ["立即安装(&I)", "7 天后提醒我(&7)", "明天(&T)", "3 天后提醒我(&3)"],
	"zh_TW": ["立即安裝(&I)", "7 天後提醒我(&7)", "明天(&T)", "3 天後提醒我(&3)"],
	"vi": ["&Cài đặt ngay", "Nhắc tôi sau &7 ngày", "&Ngày mai", "Nhắc tôi sau &3 ngày"],
	"th": ["ติดตั้งทันที(&I)", "เตือนอีก 7 วัน(&7)", "พรุ่งนี้(&T)", "เตือนอีก 3 วัน(&3)"],
	"hi": ["अभी स्थापित करें(&I)", "7 दिन बाद याद दिलाएँ(&7)", "कल(&T)", "3 दिन बाद याद दिलाएँ(&3)"],
	"id": ["&Pasang sekarang", "Ingatkan dalam &7 hari", "&Besok", "Ingatkan dalam &3 hari"],
}


def phrasesEtTextes(langue):
	"""Les paires (source, traduction) d'une langue."""
	return list(zip(PHRASES, TRADUCTIONS[langue])) + list(zip(BOUTONS_SOURCE, BOUTONS[langue]))


def ecrireManifesteDeBase():
	"""La description anglaise de addon/manifest.ini est celle de DESCRIPTIONS["en"]."""
	chemin = os.path.join(ICI, "addon", "manifest.ini")
	with open(chemin, encoding="utf-8") as f:
		texte = f.read()
	nouveau, n = re.subn(r'description = """.*?"""', lambda m: 'description = """%s"""' % DESCRIPTIONS["en"], texte, flags=re.S)
	assert n == 1, "description introuvable dans manifest.ini"
	with open(chemin, "w", encoding="utf-8", newline="\n") as f:
		f.write(nouveau)


def echapper(texte):
	return texte.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def contenuPo(langue):
	"""Le fichier nvda.po de la langue, tel que ecrire() l'écrit."""
	lignes = [
		"# Discord App Access, %s." % langue,
		'msgid ""',
		'msgstr ""',
		'"Project-Id-Version: discordAppAccess\\n"',
		'"Language: %s\\n"' % langue,
		'"MIME-Version: 1.0\\n"',
		'"Content-Type: text/plain; charset=UTF-8\\n"',
		'"Content-Transfer-Encoding: 8bit\\n"',
		"",
	]
	for source, traduction in phrasesEtTextes(langue):
		lignes += ['msgid "%s"' % echapper(source), 'msgstr "%s"' % echapper(traduction), ""]
	return "\n".join(lignes)


def cheminPo(langue):
	return os.path.join(LOCALE, langue, "LC_MESSAGES", "nvda.po")


def ecrire():
	ecrireManifesteDeBase()
	for langue, textes in sorted(TRADUCTIONS.items()):
		assert len(textes) == len(PHRASES), langue
		os.makedirs(os.path.dirname(cheminPo(langue)), exist_ok=True)
		with open(cheminPo(langue), "w", encoding="utf-8", newline="\n") as f:
			f.write(contenuPo(langue))
		with open(os.path.join(LOCALE, langue, "manifest.ini"), "w", encoding="utf-8", newline="\n") as f:
			f.write('summary = "Discord App Access"\ndescription = """%s"""\n' % DESCRIPTIONS[langue])


def phrasesDuCode():
	"""Toutes les chaînes passées à _() dans les sources de l'extension."""
	trouvees = set()
	for racine, _dossiers, fichiers in os.walk(os.path.join(ICI, "addon")):
		for nom in fichiers:
			if nom.endswith(".py"):
				with open(os.path.join(racine, nom), encoding="utf-8") as f:
					source = f.read()
				for m in re.finditer(r"\b_\(\s*((?:\"(?:[^\"\\]|\\.)*\"\s*)+)\)", source):
					trouvees.add("".join(ast.literal_eval(p) for p in re.findall(r"\"(?:[^\"\\]|\\.)*\"", m.group(1))))
	return trouvees


def verifier():
	erreurs = []
	code = phrasesDuCode()
	connues = set(PHRASES) | set(BOUTONS_SOURCE)
	if code != connues:
		erreurs.append("phrases du code absentes de la liste : %s ; en trop : %s" % (code - connues, connues - code))
	if set(BOUTONS) != set(TRADUCTIONS):
		erreurs.append("langues des boutons différentes : %s" % (set(BOUTONS) ^ set(TRADUCTIONS)))
		return erreurs
	if set(DESCRIPTIONS) != set(TRADUCTIONS) | {"en"}:
		erreurs.append("langues des descriptions différentes : %s" % (set(DESCRIPTIONS) ^ (set(TRADUCTIONS) | {"en"})))
		return erreurs
	# Chaque description garde les mêmes points que l'anglaise, et les noms qu'on ne traduit pas.
	modele = DESCRIPTIONS["en"].split("\n")
	for langue, texte in DESCRIPTIONS.items():
		if len(texte.split("\n")) != len(modele):
			erreurs.append("%s : la description n'a pas %d lignes" % (langue, len(modele)))
		for repere in ("NVDA+alt+m", "NVDA+alt+n", "NVDA+alt+r", "NVDA+F7", "Phoenix", "Rust", "7", "GitHub", "Discord Message Hotkeys", "NVDA+alt+f", "NVDA+alt+p"):
			if repere.lower() not in texte.lower():
				erreurs.append("%s : %r manque dans la description" % (langue, repere))
	for langue, textes in TRADUCTIONS.items():
		if len(textes) != len(PHRASES) or len(BOUTONS[langue]) != len(BOUTONS_SOURCE):
			erreurs.append("%s : nombre de textes" % langue)
			continue
		for source, traduction in phrasesEtTextes(langue):
			if set(re.findall(r"\{\w+\}", source)) != set(re.findall(r"\{\w+\}", traduction)):
				erreurs.append("%s : variables différentes dans %r" % (langue, traduction))
			if source.count("&") != traduction.count("&"):
				erreurs.append("%s : lettre de raccourci (&) manquante dans %r" % (langue, traduction))
		# Les trois choix du menu des corrections : une lettre de raccourci chacun.
		menu = [textes[PHRASES.index(p)] for p in ("&Ignore", "&Add to dictionary", "&Discord menu")]
		lettresMenu = [t[t.index("&") + 1].lower() for t in menu if "&" in t]
		if len(set(lettresMenu)) != len(lettresMenu):
			erreurs.append("%s : deux choix du menu des corrections ont la même lettre" % langue)
		# Les cases et les boutons du panneau des paramètres : une lettre de raccourci chacune.
		cases = [textes[PHRASES.index(p)] for p in (
			"Use &browse mode in the new Discord app", "Read &new messages of the open channel automatically",
			"Report who is &typing in the open conversation", "Check for &updates on GitHub automatically",
			"Also offer &pre-release versions (test versions)", "Check for a &stable update", "Check for a pre-&release")]
		lettresCases = [t[t.index("&") + 1].lower() for t in cases if "&" in t]
		if len(set(lettresCases)) != len(lettresCases):
			erreurs.append("%s : deux cases ou boutons des paramètres ont la même lettre" % langue)
		lettres = [t[t.index("&") + 1].lower() for t in BOUTONS[langue]]
		if len(set(lettres)) != len(lettres):
			erreurs.append("%s : deux boutons ont la même lettre de raccourci" % langue)
		# Le fichier de langue lu par NVDA doit être celui de cette liste (16/12 : deux phrases ajoutées le
		# 15/12 restaient en anglais, nvda.po n'avait pas été réécrit).
		try:
			with open(cheminPo(langue), encoding="utf-8") as f:
				ecrit = f.read()
		except OSError:
			ecrit = None
		if ecrit is None or ecrit.replace("\r\n", "\n") != contenuPo(langue):
			erreurs.append("%s : nvda.po pas à jour (lancer python traductions.py)" % langue)
	return erreurs


if __name__ == "__main__":
	if "--verifier" in sys.argv:
		erreurs = verifier()
		print("\n".join(erreurs) or "Traductions complètes : %d langues, %d phrases." % (len(TRADUCTIONS), len(PHRASES)))
		sys.exit(1 if erreurs else 0)
	ecrire()
	print("Écrit : %d langues." % len(TRADUCTIONS))
