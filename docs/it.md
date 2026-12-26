# Discord App Access

Rende utilizzabili con NVDA entrambe le app desktop di Discord: la nuova app (Phoenix) e quella più vecchia. Funziona in tutte le lingue di Discord. Richiede NVDA 2025.1 o successivo.

## Due modi di usare Discord

Premi NVDA+alt+n in Discord per passare dall'uno all'altro, in qualsiasi momento; NVDA dice quale è attivo. La scelta resta dopo il riavvio di NVDA.

- Il modo del componente aggiuntivo (attivo per impostazione predefinita): modalità navigazione, come in una pagina web, con tutti i miglioramenti descritti sotto.
- Il modo proprio di Discord: il componente aggiuntivo non crea alcuna pagina. Ci si muove con i tasti di Discord (Tab, frecce, F6), e tutti i tasti di Discord arrivano a Discord, come Q, R o E su un messaggio.

La stessa scelta si trova nelle impostazioni di NVDA, categoria Discord App Access: «Usa la modalità navigazione in Discord».

## Tasti

Questi tasti funzionano solo in Discord. Possono essere cambiati nei Gesti di input di NVDA, categoria Discord.

- NVDA+F5: rilegge l'intera finestra (nuova app).
- NVDA+F7: elenco di titoli, collegamenti, pulsanti e altri elementi (nuova app).
- Esc: chiude la finestra di dialogo in cui ti trovi; nel campo del messaggio, torna alla modalità navigazione.
- Ctrl+Fine: nell'elenco dei messaggi, va all'ultimo messaggio.
- Applicazioni o Maiusc+F10: menu dell'elemento su cui ti trovi; su una parola scritta male, le correzioni.
- NVDA+alt+f: elenca gli errori di ortografia del campo del messaggio.
- NVDA+alt+p: in un canale vocale, dice il ping; premuto due volte, anche la media e la perdita di pacchetti.
- Ctrl+Maiusc+M e Ctrl+Maiusc+D: tasti di Discord per microfono e audio; NVDA dice cosa è cambiato.
- Ctrl+6: apre il 6° server, sulle tastiere in cui questo tasto dà "-" (AZERTY francese).
- NVDA+alt+m: torna all'ultima voce del menu (vecchia app).
- NVDA+alt+r: salva un rapporto anonimo sull'elemento corrente.
- NVDA+alt+n: passa dal modo del componente aggiuntivo al modo proprio di Discord e viceversa (modalità navigazione attiva o disattivata).

## Impostazioni

Nelle impostazioni di NVDA, la categoria Discord App Access ha tre opzioni:

- Usa la modalità navigazione in Discord (attiva per impostazione predefinita). Quando è disattivata, il componente aggiuntivo non crea alcuna pagina: si usa l'accesso da tastiera proprio di Discord (Tab, frecce, F6), e tutti i tasti di Discord arrivano a Discord, come Q, R o E su un messaggio. NVDA+alt+n fa lo stesso.
- Controlla gli aggiornamenti su GitHub una volta al giorno (non viene mostrata quando il componente aggiuntivo proviene dall'Add-on Store).
- Proponi anche le versioni preliminari (disattivata per impostazione predefinita; non viene mostrata quando il componente aggiuntivo proviene dall'Add-on Store). Le versioni preliminari sono versioni di prova pubblicate su GitHub prima di quella ufficiale. Sono meno collaudate e possono avere più errori delle versioni stabili.

## Nuova app

- L'accesso da tastiera di Discord funziona: F6 passa da un'area all'altra, Tab da un elemento all'altro. Il componente aggiuntivo aggiunge la modalità navigazione sopra, come con la vecchia app.
- Nelle finestre di Discord (messaggi fissati, posta in arrivo), il messaggio sotto il cursore di NVDA viene evidenziato con il mouse, così si possono raggiungere i pulsanti che compaiono solo sotto il mouse, come «Vai». Discord deve essere in primo piano.
- La modalità navigazione funziona come in una pagina web: frecce, tasti di navigazione rapida (H per i messaggi, D per le regioni, B per i pulsanti, K per i collegamenti, E per i campi di testo, I per gli elementi di elenco), Invio per attivare.
- La pagina segue Discord da sola: nuovi messaggi, cambi di canale.
- Quando si cambia canale, il focus va nel campo del messaggio; dove non si può scrivere, il cursore va sull'ultimo messaggio.
- I messaggi più vecchi si caricano quando raggiungi la cima di un canale; gli elenchi lunghi (amici, membri) si caricano quando ne raggiungi la fine.
- Invio su un server o un messaggio diretto lo apre; su una categoria di canali, la comprime o la espande.
- Le parole scritte male riproducono il suono di errore di NVDA mentre scrivi.
- Microfono e audio sono interruttori: premi X per raggiungerli.
- La virgola e Maiusc+virgola saltano alla fine o all'inizio di un elenco o di un messaggio.
- Se Discord si blocca, NVDA lo dice invece di bloccarsi con lui.

## Vecchia app

- I menu contestuali vengono letti per intero; sul cursore del volume utente, sinistra e destra cambiano il volume, su e giù si spostano nel menu.
- L'elenco dei server passa da solo alla modalità focus.
- Quando si cambia canale, il focus va nel campo del messaggio, non nell'elenco dei membri.

## Aggiornamenti

Una volta al giorno, il componente aggiuntivo controlla su GitHub se c'è una nuova versione e chiede prima di installarla. Con «Proponi anche le versioni preliminari» selezionata, propone anche le versioni di prova e lo dice nella sua domanda. Le versioni preliminari sono meno collaudate e possono avere più errori delle versioni stabili. Non c'è alcun controllo se è stato installato dall'Add-on Store: lo aggiorna lo Store.

## Segnalare un problema

Premi NVDA+alt+r sull'elemento in cui si verifica il problema. Il rapporto viene salvato in `%APPDATA%\nvda\discordAppAccess-reports`. È anonimo: i nomi di persone, server e canali, i messaggi e i numeri vengono sostituiti da codici neutri (m1, m2, 0) prima del salvataggio. Invialo con una descrizione su [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Domande, idee e commenti sono benvenuti nelle [discussioni](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenza

GNU General Public License version 2. Autore: Naxedim.
