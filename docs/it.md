# Discord App Access

Rende utilizzabili con NVDA entrambe le app desktop di Discord: la nuova app (Phoenix) e quella più vecchia. Funziona in tutte le lingue di Discord. Richiede NVDA 2025.1 o successivo.

## Due modi di usare Discord

Nella nuova app, premi NVDA+alt+n per passare dall'uno all'altro, in qualsiasi momento; NVDA dice quale è attivo. La scelta resta dopo il riavvio di NVDA.

- Il modo del componente aggiuntivo (attivo per impostazione predefinita): modalità navigazione, come in una pagina web, con tutti i miglioramenti descritti sotto.
- Il modo proprio di Discord: il componente aggiuntivo non crea alcuna pagina. Ci si muove con i tasti di Discord (Tab, frecce, F6), e tutti i tasti di Discord arrivano a Discord, come Q, R o E su un messaggio.

La stessa scelta si trova nelle impostazioni di NVDA, categoria Discord App Access: «Usa la modalità navigazione nella nuova app di Discord». La vecchia app è già una pagina web: mantiene sempre la modalità navigazione, e lì basta NVDA+spazio per usare i tasti di Discord.

## Tasti

Questi tasti funzionano solo in Discord. Quelli che iniziano con NVDA+alt si possono cambiare: mentre sei in Discord, apri il menu di NVDA, Preferenze, Gesti e tasti di immissione, categoria Discord.

- NVDA+F5: rilegge l'intera finestra (nuova app).
- NVDA+F7: elenco di titoli, collegamenti, pulsanti e altri elementi (nuova app).
- Esc: chiude la finestra di dialogo in cui ti trovi; nel campo del messaggio, torna alla modalità navigazione.
- Ctrl+Fine: nell'elenco dei messaggi, va all'ultimo messaggio.
- Applicazioni o Maiusc+F10: menu dell'elemento su cui ti trovi; su una parola scritta male, le correzioni.
- NVDA+alt+f: elenca gli errori di ortografia del campo del messaggio.
- NVDA+alt+p: in un canale vocale, dice il ping; premuto due volte, anche la media e la perdita di pacchetti (nuova app).
- NVDA+alt+i: legge l'ultimo messaggio, poi i precedenti; NVDA+alt+o torna verso l'ultimo. Si resta dove si è, anche a metà di una frase (nuova app).
- NVDA+alt+a: legge automaticamente i nuovi messaggi, o smette di farlo (nuova app).
- NVDA+alt+e: dice chi sta scrivendo (nuova app).
- NVDA+alt+v: mette un'ancora sul canale o server in cui ti trovi, o la rimuove; NVDA+alt+d: elenco delle ancore; NVDA+alt+q e NVDA+alt+w: ancora precedente e successiva (nuova app, sperimentale, disattivato per impostazione predefinita).
- Ctrl+Maiusc+M e Ctrl+Maiusc+D: tasti di Discord per microfono e audio; NVDA dice cosa è cambiato.
- Ctrl+6: apre il 6° server, sulle tastiere in cui questo tasto dà "-" (AZERTY francese).
- NVDA+alt+m: torna all'ultima voce del menu (vecchia app).
- NVDA+alt+r: salva un rapporto anonimo sull'elemento corrente.
- NVDA+alt+n: passa dal modo del componente aggiuntivo al modo proprio di Discord e viceversa, modalità navigazione attiva o disattivata (nuova app).

## Impostazioni

Nelle impostazioni di NVDA, la categoria Discord App Access ha dodici opzioni e due pulsanti:

- Usa la modalità navigazione nella nuova app di Discord (attiva per impostazione predefinita). Quando è disattivata, il componente aggiuntivo non crea alcuna pagina: si usa l'accesso da tastiera proprio di Discord (Tab, frecce, F6), e tutti i tasti di Discord arrivano a Discord, come Q, R o E su un messaggio. NVDA+alt+n fa lo stesso. La vecchia app non cambia.
- Focus all'apertura di un canale («Nel campo del messaggio» per impostazione predefinita): in entrambe le app. In un canale dove non si può scrivere, la prima scelta legge l'ultimo messaggio.
- Leggi automaticamente i nuovi messaggi del canale aperto (disattivata per impostazione predefinita): NVDA dice l'autore e il testo di ogni messaggio che arriva, mentre si resta nel campo del messaggio. In un canale molto attivo parla spesso. NVDA+alt+a fa la stessa cosa.
- Annuncia i nuovi messaggi come («Autore e testo» per impostazione predefinita): l'autore e il testo, solo l'autore o solo un breve suono.
- Numero massimo di nuovi messaggi letti in una volta (5 per impostazione predefinita, da 1 a 20): quando ne arrivano di più insieme, NVDA dice quanti sono, poi legge solo gli ultimi.
- Lunghezza dei nuovi messaggi («Messaggio intero» per impostazione predefinita): NVDA interrompe i messaggi lunghi dopo 100, 200, 500 o 1000 caratteri e dice che il messaggio è stato troncato. NVDA+alt+i legge sempre il messaggio intero.
- Orario dei messaggi («Quando si rileggono i messaggi» per impostazione predefinita): non viene mai detto, viene detto con NVDA+alt+i e NVDA+alt+o, oppure viene sempre detto, anche quando arriva un messaggio.
- Annuncia chi sta scrivendo nella conversazione aperta (attivata per impostazione predefinita), come nella vecchia app.
- Lingua del controllo ortografico («Automatica» per impostazione predefinita, la lingua di NVDA): una delle lingue per cui Windows ha un dizionario.
- Usa le ancore su canali e server (sperimentale, disattivata per impostazione predefinita): solo nella nuova app. Un'ancora segna un canale o un server per ritrovarlo in fretta. Nell'elenco (NVDA+alt+d), Invio apre l'ancora, anche su un altro server, e Canc la rimuove. L'elenco è un albero: ogni server, con i suoi canali sotto. NVDA+alt+q e NVDA+alt+w spostano soltanto il focus, tra le ancore del server aperto. Non si entra mai in un canale vocale: il focus ci va sopra, e sei tu a premere Invio. Le ancore sono salvate solo sul tuo computer.
- Cerca automaticamente aggiornamenti su GitHub (non viene mostrata quando il componente aggiuntivo proviene dall'Add-on Store).
- Proponi anche le versioni in anteprima (disattivata per impostazione predefinita; non viene mostrata quando il componente aggiuntivo proviene dall'Add-on Store). Le versioni preliminari sono versioni di prova pubblicate su GitHub prima di quella ufficiale. Sono meno collaudate e possono avere più errori delle versioni stabili.
- Cerca una versione stabile e Cerca una versione in anteprima: due pulsanti che cercano subito su GitHub (non vengono mostrati quando il componente aggiuntivo proviene dall'Add-on Store).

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
- Quando si cambia canale, il focus va nel campo del messaggio, non nell'elenco dei membri, e la modalità navigazione resta attiva: premi Invio per scrivere.

## Aggiornamenti

A ogni avvio di NVDA, e poi ogni 3 ore, il componente aggiuntivo controlla su GitHub se c'è una nuova versione e chiede prima di installarla: ora, domani, tra 3 giorni o tra 7 giorni. Chiudere la domanda la rimanda di un giorno. Con «Proponi anche le versioni in anteprima» selezionata, propone anche le versioni di prova e lo dice nella sua domanda. Le versioni preliminari sono meno collaudate e possono avere più errori delle versioni stabili. Non c'è alcun controllo se è stato installato dall'Add-on Store: lo aggiorna lo Store.

## Segnalare un problema

Premi NVDA+alt+r sull'elemento in cui si verifica il problema. Il rapporto viene salvato in `%APPDATA%\nvda\discordAppAccess-reports`. È anonimo: i nomi di persone, server e canali, i messaggi e i numeri vengono sostituiti da codici neutri (m1, m2, 0) prima del salvataggio. Invialo con una descrizione su [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Domande, idee e commenti sono benvenuti nelle [discussioni](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenza

GNU General Public License version 2. Autore: Naxedim.

## Note di versione

La versione più recente è la prima.

### 1.5.1

#### Novità

- Nuova app: scegli come vengono annunciati i nuovi messaggi (autore e testo, solo l'autore o un suono), quanti ne vengono letti in una volta e quanto possono essere lunghi.
- Nuova app: scegli quando viene detto l'orario dei messaggi.
- Nuova app: scegli la lingua del controllo ortografico.
- Entrambe le app: scegli dove va il focus all'apertura di un canale (campo del messaggio, ultimo messaggio o dove lo mette Discord).
- Nuova app, sperimentale: ancore su canali e server, per ritrovarli in fretta. Si attivano nelle impostazioni.

#### Correzioni

- Nuova app: una parola scritta male viene sostituita prima dopo che hai scelto la correzione.

### 1.5.0

#### Novità

- Nuova app: NVDA può leggere i nuovi messaggi del canale aperto appena arrivano. Disattivato per impostazione predefinita; NVDA+alt+a lo attiva o lo disattiva.
- Nuova app: NVDA+alt+i e NVDA+alt+o rileggono gli ultimi messaggi senza lasciare il campo del messaggio.
- Nuova app: NVDA dice chi sta scrivendo, come nella vecchia app; NVDA+alt+e lo dice a richiesta.
- Vecchia app: NVDA+alt+n e NVDA+alt+p dicono che sono per la nuova app.

#### Correzioni

- Nuova app: dopo NVDA+alt+n, la modalità navigazione funziona subito.
- Nuova app: quando si cambia canale, il focus va nel campo del messaggio senza esserti tolto se stai già facendo altro.
- Nuova app: quando Discord si blocca, NVDA non aspetta più insieme a lui e dice che Discord non risponde.
- Nuova app: il testo che hai appena inviato non viene più riletto.
- Nuova app: K, B e F mettono il cursore sull'elemento stesso, non più subito prima.
- Nuova app: NVDA+F7 ordina i titoli per livello e agisce sull'elemento scelto anche se la pagina è cambiata.
- Nuova app: Dire tutto non fa più scorrere i messaggi mentre li legge.
- Nuova app: il ritorno ai messaggi recenti si interrompe appena fai qualcos'altro.
- Nuova app: premuto due volte, NVDA+alt+p legge solo i dettagli della voce.
- Nuova app: NVDA+alt+r scrive sempre un rapporto, anche quando la pagina non può essere letta.
- Entrambe le app: gli aggiornamenti vengono cercati davvero ogni 3 ore, e di nuovo dopo 5 minuti quando manca la rete.
- Entrambe le app: quando viene proposto un aggiornamento, il focus è su Domani, così un Invio premuto in quel momento non lo installa; la domanda viene ripetuta quando torni alla sua finestra.
- Entrambe le app: un aggiornamento già installato non viene più riproposto prima del riavvio di NVDA.

### 1.4.2

#### Novità

- Nuova app: lettura più veloce; un nuovo messaggio o una reazione aggiorna solo la parte della finestra in cui avviene.
- Nuova app: i campi di ricerca (ricerca nel server, Ctrl+K, emoji) sono campi di testo; il tasto E li raggiunge.
- Nuova app: NVDA+alt+p dice subito il ping; premuto due volte, anche la media e la perdita di pacchetti.
- Nuova app: il tasto D raggiunge tutte le regioni di Discord, e il canale aperto viene annunciato come pagina corrente.
- Nuova app: una voce di menu che apre altre voci viene annunciata come sottomenu.
- Vecchia app: quando si cambia canale, il focus va nel campo del messaggio invece che nell'elenco dei membri.
- Vecchia app: quando si cambia canale, la modalità navigazione resta attiva nel campo del messaggio; premi Invio per scrivere.
- Vecchia app: NVDA+alt+n e l'impostazione della modalità navigazione non la riguardano più; mantiene sempre la modalità navigazione.
- Entrambe le app: dove non si può scrivere, il cursore va sull'ultimo messaggio e NVDA lo legge.
- Entrambe le app: due pulsanti nelle impostazioni, per cercare un aggiornamento stabile o una versione preliminare.
- Entrambe le app: gli aggiornamenti vengono cercati a ogni avvio di NVDA e ogni 3 ore; la domanda si può rimandare di 1, 3 o 7 giorni, e chiuderla la rimanda di un giorno.
- Entrambe le app: i rapporti non conservano nulla dei testi, nemmeno la lunghezza delle parole.
- Questa guida ha le note di versione.

#### Correzioni

- Nuova app: quando si cambia canale, il focus va nel campo del messaggio in modo più affidabile.
- Nuova app: Ctrl+Fine nell'elenco dei messaggi va sempre all'ultimo messaggio, e molto più velocemente.
- Nuova app: nessuna parola di un messaggio viene più persa o tagliata.
- Nuova app: i messaggi nella posta in arrivo vengono letti con l'orario, e il nome non viene più letto due volte.
- Nuova app: quando l'elemento sotto il cursore scompare, il cursore resta vicino al suo posto.
- Nuova app: il tasto Applicazioni apre il menu dell'elemento giusto anche quando è fuori dallo schermo, poi torna nello stesso punto.
- Nuova app: attività, tag dei server e schede dei collegamenti vengono letti per intero.

### 1.4.0

#### Novità

- Entrambe le app: NVDA+alt+n passa dalla modalità navigazione del componente aggiuntivo all'accesso da tastiera proprio di Discord e viceversa.
- Entrambe le app: categoria Discord App Access nelle impostazioni di NVDA.
- Entrambe le app: questa guida, nelle 30 lingue di Discord.
- Entrambe le app: i rapporti sono anonimi.
- Nuova app: quando si cambia server o canale, il focus va nel campo del messaggio.
- Nuova app: dopo aver scorso verso l'alto, un pulsante dopo l'elenco dei messaggi riporta ai messaggi recenti; Ctrl+Fine fa lo stesso.
- Nuova app: virgola e Maiusc+virgola saltano alla fine o all'inizio di un elenco o di un messaggio.
- Nuova app: Ctrl+6 apre il 6° server sulle tastiere in cui questo tasto dà "-".
- Nuova app: Invio comprime o espande una categoria di canali e apre i pulsanti che hanno un menu.
- Nuova app: Esc chiude la posta in arrivo, le impostazioni e le altre finestre di dialogo; nel campo del messaggio, torna alla modalità navigazione.
- Nuova app: si possono raggiungere i pulsanti che compaiono solo sotto il mouse, come «Vai».
- Nuova app: NVDA+alt+p dice il ping in un canale vocale.
- Nuova app: se Discord si blocca, NVDA lo dice invece di bloccarsi con lui.

#### Correzioni

- Nuova app: la scrittura nel campo del messaggio non ha più ritardi.
- Nuova app: i messaggi di più righe vengono letti per intero, riga per riga.
- Nuova app: un messaggio che ne segue un altro della stessa persona dice il suo orario.
- Nuova app: il testo di un messaggio modificato non viene più letto come titolo.
- Nuova app: i messaggi più vecchi e gli elenchi lunghi (amici, membri) si caricano completamente mentre li leggi.
- Nuova app: i messaggi diretti non letti in cima all'elenco dei server sono uno per riga, e ognuno si può aprire.
- Nuova app: Invio non può più inviare una bozza per errore.
- Nuova app: dopo l'invio di un messaggio, la sua ultima parola non si attacca più alla prima parola del successivo.
- Nuova app: la durata della chiamata non interrompe più la voce.
- Nuova app: nelle impostazioni, il pulsante di opzione scelto viene annunciato come selezionato e i valori vengono letti una sola volta.

### 1.3.1

#### Novità

- Entrambe le app: NVDA+alt+f elenca gli errori di ortografia del campo del messaggio.
- Nuova app: le parole scritte male riproducono un suono mentre scrivi, e il tasto Applicazioni propone le correzioni.
- Nuova app: i messaggi più vecchi si caricano quando raggiungi la cima di un canale.

#### Correzioni

- Nuova app: nel campo del messaggio, il tasto Applicazioni apre il menu della parola al cursore.
- Nuova app: il testo del campo del messaggio viene letto una sola volta.

### 1.3.0

#### Novità

- Supporto per la nuova app di Discord (Phoenix): modalità navigazione come in una pagina web, con tasti di navigazione rapida, titoli e regioni, in una pagina che segue Discord da sola.
- Nuova app: Invio su un server o un messaggio diretto lo apre.
- Nuova app: microfono e audio sono interruttori; Ctrl+Maiusc+M e Ctrl+Maiusc+D dicono cosa è cambiato.
- Nuova app: il tasto Applicazioni apre il menu dell'elemento su cui ti trovi.

### 1.2.1

#### Correzioni

- La domanda sull'aggiornamento non blocca più NVDA, e viene letta prima dei suoi pulsanti.

### 1.2.0

#### Correzioni

- Il componente aggiuntivo funziona insieme al componente aggiuntivo Discord Message Hotkeys.

### 1.1.0

#### Novità

- Il componente aggiuntivo controlla gli aggiornamenti una volta al giorno; puoi installare subito, o farti chiedere di nuovo domani o tra 7 giorni.

### 1.0.0

Prima versione pubblica, per la vecchia app.

#### Novità

- I menu contestuali vengono letti per intero; sul cursore del volume utente, su e giù si spostano nel menu.
- L'elenco dei server passa da solo alla modalità focus.
- I pulsanti di fotocamera, condivisione dello schermo e attività dicono cosa fanno.
- Il componente aggiuntivo parla le 30 lingue di Discord e controlla gli aggiornamenti su GitHub.
