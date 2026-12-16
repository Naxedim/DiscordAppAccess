# Discord App Access

Discord App Access è un componente aggiuntivo di NVDA che rende più facili da usare con uno screen reader entrambe le app desktop di Discord:

- la **nuova app**, scritta in Rust (Discord la chiama Phoenix; si può scegliere in Impostazioni > Phoenix);
- la **vecchia app**, basata su Chromium.

Funziona in tutte le lingue di Discord: si basa sulla struttura delle app, mai sui loro testi. I suoi messaggi e questa guida sono disponibili nelle 30 lingue di Discord.

## Installazione

1. Scaricate il file `.nvda-addon` dall'[ultima versione](https://github.com/Naxedim/DiscordAppAccess/releases/latest), oppure installate il componente aggiuntivo dall'Add-on Store di NVDA.
2. Aprite il file e confermate: NVDA installa il componente aggiuntivo e chiede di riavviarsi.
3. Se usavate il precedente componente aggiuntivo chiamato "Discord Phoenix Access" o "discordAccess", rimuovetelo: Discord App Access fa tutto ciò che facevano loro.

Il componente aggiuntivo richiede NVDA 2025.1 o successivo.

## Nuova app (Phoenix)

La nuova app non fornisce a NVDA alcuna pagina web: senza questo componente aggiuntivo non esiste alcuna modalità navigazione. Il componente ne costruisce una, ispirata a Discord in un browser web, con gli stessi titoli, le stesse regioni, liste e ruoli.

### Lettura della finestra

- La modalità navigazione funziona come in una pagina web: le frecce leggono la finestra, i tasti di navigazione rapida funzionano (H per ogni messaggio, D per le regioni, B per i pulsanti, K per i collegamenti, E per i campi di testo, F per i campi modulo, I per le voci di elenco), NVDA+F7 elenca gli elementi, Invio attiva, Maiusc con le frecce seleziona il testo.
- NVDA+F5 rilegge l'intera finestra.
- La pagina segue Discord: quando cambiate canale e quando arrivano nuovi messaggi, senza che dobbiate fare nulla.
- Ogni messaggio è una voce di elenco; la sua intestazione (autore e ora) è un titolo di livello 3. Un messaggio che segue un altro della stessa persona inizia con la sua ora.
- La posta in arrivo, le impostazioni, la Soundboard e la condivisione dello schermo sono finestre di dialogo, con i titoli della pagina web.
- Invio su un server o su un messaggio diretto lo apre; Invio su una categoria di canali la comprime o la espande.
- Esc chiude la finestra di dialogo in cui vi trovate, anche quando Discord ha lasciato il focus altrove. Nel campo del messaggio, Esc torna alla modalità navigazione.

### Messaggi

- Quando raggiungete i primi messaggi di un canale, vengono caricati quelli più vecchi.
- Dopo aver scorso verso l'alto, un pulsante "Vai ai messaggi recenti" segue l'ultimo messaggio caricato, e Ctrl+Fine nell'elenco dei messaggi fa lo stesso: Discord torna ai messaggi più recenti e il cursore va sull'ultimo. Altrove, Ctrl+Fine resta il tasto di NVDA.
- Gli elenchi di amici, messaggi diretti e membri caricano il resto delle voci quando ne raggiungete la fine.

### Scrittura e ortografia

La nuova app non dice a NVDA quali parole sono scritte in modo errato. Il componente aggiuntivo usa il correttore ortografico di Windows (quello usato da Edge e Word), nella lingua di NVDA, o nella lingua di Windows se quella di NVDA non ha un dizionario.

- Nel campo del messaggio, NVDA riproduce il suo suono di errore ortografico quando digitate una parola errata e legge gli errori come in un browser.
- NVDA+alt+f elenca gli errori ortografici del campo.
- Il tasto Applicazioni su una parola errata apre un menu: le correzioni, Ignora, Aggiungi al dizionario e il menu di Discord.

### Menu e interruttori

- Il tasto Applicazioni e Maiusc+F10 aprono il menu dell'elemento in cui vi trovate (la nuova app apre il menu dell'elemento sotto il mouse).
- Nei menu, le frecce non restano più bloccate sulle caselle di controllo; la freccia sinistra in un sottomenu torna alla voce che lo ha aperto.
- Microfono e audio sono interruttori (tasto X). Ctrl+Maiusc+M e Ctrl+Maiusc+D, i tasti propri di Discord, dicono che cosa è cambiato.
- I pulsanti della fotocamera, della condivisione dello schermo e delle attività dicono che cosa fanno.

### Voce

- In un canale vocale, NVDA+alt+p dice la latenza media, l'ultima latenza e la perdita di pacchetti. Il componente aggiuntivo apre la finestra dei dettagli vocali, la legge e la chiude.

### Server

- Ctrl+6 apre la 6ª voce dell'elenco dei server sulle tastiere in cui questo tasto dà "-" (AZERTY francese): la nuova app non lo fa da sola.

## Vecchia app

- I menu contestuali (tasto Applicazioni su una persona, un canale o un messaggio) vengono letti per intero, comprese le parti che Discord omette dal nome dell'opzione; un'opzione che apre un sottomenu lo dice.
- Sul cursore del volume dell'utente, le frecce sinistra e destra cambiano il volume, le frecce su e giù passano alle altre opzioni del menu.
- Quando Discord toglie il focus alla pagina mentre un menu è ancora aperto, il focus torna sull'ultima opzione. NVDA+alt+m lo fa a mano.
- L'elenco dei server passa da solo alla modalità focus: un server per riga.
- I pulsanti della fotocamera, della condivisione dello schermo e delle attività dicono che cosa fanno.

## Tasti

Tutti questi tasti funzionano solo in Discord. Possono essere modificati nei Gesti di input di NVDA, categoria Discord.

| Tasto | Azione |
| --- | --- |
| NVDA+F5 | Nuova app: rilegge l'intera finestra |
| NVDA+F7 | Nuova app: elenco degli elementi (titoli, collegamenti, pulsanti...) |
| Esc | Nuova app: chiude la finestra di dialogo in cui vi trovate; nel campo del messaggio, torna alla modalità navigazione |
| Ctrl+Fine | Nuova app, nell'elenco dei messaggi dopo aver scorso verso l'alto: torna ai messaggi più recenti |
| Applicazioni, Maiusc+F10 | Nuova app: menu dell'elemento in cui vi trovate; su una parola errata, le correzioni |
| NVDA+alt+f | Elenca gli errori ortografici del campo del messaggio |
| NVDA+alt+p | Nuova app, in un canale vocale: dice il ping della connessione |
| Ctrl+Maiusc+M, Ctrl+Maiusc+D | Nuova app: tasti propri di Discord per microfono e audio; NVDA dice che cosa è cambiato |
| Ctrl+6 | Nuova app, tastiere in cui questo tasto dà "-": apre la 6ª voce dell'elenco dei server |
| NVDA+alt+m | Vecchia app: torna all'ultima opzione del menu |
| NVDA+alt+r | Scrive un rapporto sull'elemento corrente, in entrambe le app |

## Aggiornamenti

Una volta al giorno, il componente aggiuntivo cerca una versione più recente su GitHub e chiede prima di installarla: Installa ora, Domani (anche Esc) o Ricordamelo tra 7 giorni. Questo controllo è disattivato quando il componente aggiuntivo è stato installato dall'Add-on Store di NVDA, che gestisce da sé gli aggiornamenti. È possibile assegnare un tasto per un controllo manuale nei Gesti di input di NVDA, categoria Discord.

## Che cosa fa il componente aggiuntivo al vostro posto

La nuova app non offre a NVDA alcun modo per fare alcune cose. Solo in questi casi, il componente aggiuntivo agisce come farebbe un utente, all'interno della finestra di Discord:

- **Rotellina del mouse**: per caricare i messaggi più vecchi, per riportare quelli recenti, per caricare il resto di un elenco e per rendere visibile una voce di un elenco prima che si apra il suo menu. La rotellina è un messaggio inviato alla finestra di Discord: il puntatore del mouse non si muove.
- **Clic destro**: il tasto Applicazioni e Maiusc+F10 aprono il menu dell'elemento in cui vi trovate con un clic destro nella sua posizione.
- **Tasti**: la sostituzione di una parola errata digita la correzione, tramite messaggi inviati alla finestra di Discord, non vere pressioni di tasti. Invio viene inviato per aprire un server, un messaggio diretto, un pulsante con un menu o una finestra; Esc viene inviato dopo aver rimesso il focus in una finestra di dialogo, in modo che Discord la chiuda.

Dove la nuova app offre un modo di agire tramite UI Automation, il componente aggiuntivo lo usa e non invia nulla. Nella vecchia app, il componente aggiuntivo si limita a passare a Discord i vostri tasti.

## Privacy e rete

L'unica connessione è il controllo giornaliero degli aggiornamenti verso le release GitHub di questo componente aggiuntivo (nessuna quando è stato installato dall'Add-on Store). Nulla viene raccolto né inviato altrove.

## Segnalare un problema

1. Andate sull'elemento in cui si verifica il problema e premete NVDA+alt+r: il componente aggiuntivo scrive un rapporto e dice "Rapporto di Discord salvato".
2. I rapporti si trovano nella cartella `%APPDATA%\nvda\discordAppAccess-reports`. Possono contenere nomi di persone, server e canali: leggeteli prima di condividerli.
3. Aprite una segnalazione su [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) con il rapporto e ciò che avete fatto.

## Altri componenti aggiuntivi

Discord App Access funziona insieme al componente aggiuntivo Discord Message Hotkeys: NVDA carica un solo modulo per Discord, quindi questo componente aggiuntivo mette il proprio per primo e si appoggia all'altro, i cui tasti continuano a funzionare. Nessun'altra applicazione e nessun altro componente aggiuntivo è interessato.

## Licenza

GNU General Public License versione 2. Autore: Naxedim.
