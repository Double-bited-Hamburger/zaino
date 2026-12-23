# Novità

## 0.8.1

- **L'app Android si aggiorna da dentro**: quando esce una versione nuova te lo dice in alto. Tocchi «Aggiorna ora», Zaino scarica l'APK da GitHub, ne controlla l'impronta SHA-256 e apre l'installazione di Android, dove confermi. La prima volta Android chiede di permettere a Zaino di installare app. I dati restano. Da Profili → Aggiornamenti puoi controllare subito o spegnere il controllo.
- Chi ha la 0.8.0 o una versione precedente installa questa a mano un'ultima volta, dalle Release.

## 0.8.0

- Grafica nuova, «Foglio», per PC e telefono: carta, una colonna sola, righe sottili e un calendario pulito (temi Automatico, Chiaro e Scuro).
- Solo tre voci: **Oggi**, **Diario** e **Menu**. Voti, orario, compiti, circolari, assenze, carico di lavoro, PDF, profili e tema si aprono da «Menu».
- «Oggi» dice subito come va: media, compiti per domani, verifiche, ore di assenza rimaste e cosa mettere nello zaino.
- **Orario come in Untis**: un giorno per colonna, un blocco colorato per lezione, lungo quanto dura, con materia, docente e aula. Le ore doppie sono un blocco solo, le supplenze mostrano barrato chi doveva esserci, le ore annullate sono tratteggiate in rosso e una riga segna che ora è. Tocca un blocco per i dettagli.
- **Più da leggere**: materie e testo dei compiti con un carattere da rivista, e i bottoni rispondono al tocco.
- Il tema «Ultra» non c'è più: chi l'aveva scelto passa ad «Automatico», e i widget restano in stile Nothing.
- **Medie con i pesi del registro**: su Argo un voto può valere il 50% o il 30%, e Zaino lo contava intero. Ora medie, «che voto mi serve» e simulatore tornano con quelle del registro, e accanto al voto è scritto quanto vale.
- **Niente più «Telecomunicazioni / Educazione civica»**: le verifiche di un docente che fa anche educazione civica vanno alla sua materia (a educazione civica solo se il testo la nomina).
- **Limite di assenze giusto anche sotto le vacanze**: le ore della settimana si prendono anche dal registro, non solo dalle due settimane di WebUntis (a Natale il limite risultava meno della metà).
- **PDF**: quello della settimana elenca anche compiti e verifiche dei giorni senza lezioni; quello di tutti i compiti ripete la data su ogni riga; un docente non compare più due volte nella stessa ora.
- **Compiti rifatti**: ogni compito è un riquadro con la spunta, la materia nel suo colore e il testo intero. Sotto ci sono le etichette prese dal testo stesso: pagine («Pag. 838–841»), esercizi («6 esercizi», «Es. 1–4»), capitoli, Teams o Classroom, quaderno. Se il testo non le dice, non ci sono: niente di inventato. In ogni giorno vengono prima i compiti da fare, poi quelli fatti, sbiaditi.
- **Sul PC la settimana è a colonne**: la colonna di oggi è più larga e ha l'intestazione piena del colore del tema con scritto «Oggi», i giorni liberi sono stretti. Un compito scaduto e non fatto è rosso, con scritto «Scaduto».
- **Una materia alla volta**: le pillole sotto la ricerca mostrano solo i compiti di quella materia, nella settimana, negli scaduti e in «Tutti i compiti da fare». Sul telefono stanno su una riga che scorre di lato.
- **Il dettaglio di un compito**: tocca il testo e si apre da solo, più grande, con le etichette, chi l'ha assegnato, «Copia testo» e «Segna come fatto».
- **«Annulla» dopo una spunta**: quando spunti un compito compare per qualche secondo un avviso in basso con «Annulla», in tutte le schede.
- **Scaduti con «Segna come fatto»**: gli scaduti degli ultimi giorni sono riquadri con la data e il bottone per spuntarli, e «Mostra anche i fatti» per rivedere quelli già spuntati.
- **La mappa dell'anno più leggibile**: caselle più grandi sul PC e tutti i giorni scritti, da lunedì a sabato. La domenica compare solo se qualcosa scadeva di domenica.
- Sul PC accanto a «Diario» c'è quanti compiti restano da fare.

## 0.7.2

- **Argo si aggiorna di nuovo**: dal 17 novembre «Aggiorna» diceva «Argo ha dato una risposta illeggibile (/login, HTTP 503)», anche se l'app ufficiale funzionava. Argo ha spostato i dati del registro su un altro indirizzo (`didattica.portaleargo.it/famiglia/api/`) e quello vecchio risponde 503 a tutti; ora Zaino usa quello nuovo, con le intestazioni che il nuovo server richiede. Password, profili e dati salvati non cambiano.
- **Un aspetto nuovo, con le icone**: ogni sezione, ogni tessera coi numeri e ogni bottone ha la sua icona, e ogni materia la sua (Σ per matematica, la provetta per scienze, il globo per geografia…) nell'orario, nei compiti, nelle verifiche e nei voti. Le frecce e i segni di spunta scritti come lettere (✓ → ▲ ▼ ✕) sono diventati icone vere. Angoli più morbidi e un carattere nuovo, **Nunito**, uguale su PC e telefono: sta dentro l'app, non si scarica niente da Internet.
- **Zaino, la mascotte**: uno zainetto che compare quando una lista è vuota, con la faccia giusta per l'occasione: contento se hai fatto tutto, in festa se non ci sono verifiche, addormentato nei giorni senza lezioni, pensieroso se mancano i dati, con la lente se una ricerca non trova niente. Nella pagina dei profili saluta. Prende i colori del tema (nero e azzurro con Ultra, bianco e rosso con Nothing; con Terminale resta solo il testo).
- **Sul PC, Oggi diventa una plancia**: la pagina usa tutto lo schermo (fino a 2560 pixel) e Oggi mette uno accanto all'altro i riquadri di tutte le schede: la lezione adesso, l'orario, i compiti per domani, le verifiche, i voti recenti e in più, quando c'è spazio, i prossimi 14 giorni, le medie di ogni materia coi loro andamenti, cosa fare adesso, il mese, le assenze e le ultime circolari. Ogni riquadro ha «Apri» per andare alla scheda completa; un giorno del mese apre l'Agenda su quel giorno. Su uno schermo da 1920 pixel ci stanno quattro colonne, su uno da 2560 sei. Sul telefono Oggi resta com'era, una colonna.
- **Menu laterale riducibile**: sul PC il bottone accanto al tema riduce il menu alle sole icone e lascia più spazio ai riquadri. Zaino se lo ricorda.
- **Le altre schede sfruttano lo spazio**: con uno schermo largo l'Agenda mette affiancati calendario, giorno scelto e «Da tenere d'occhio»; le circolari vanno su tre o quattro colonne; nei Compiti gli scaduti stanno accanto alla mappa dell'anno.

## 0.7.1

- **L'app Android si apre di nuovo**: all'avvio diceva «L'app non è riuscita ad avviarsi», perché nell'APK mancava il file degli aggiornamenti (`aggiornamenti.py`) che il server carica appena parte. Ora c'è, e una prova nuova (`prove/test_apk.py`) controlla che nell'APK ci siano tutti i file che l'app importa.

## 0.7.0

- **Circolari della scuola**: una scheda nuova con le ultime circolari, prese dal sito pubblico della scuola su trasparenza-pa.net, lo stesso che usa il bot Telegram delle circolari. Non serve nessuna password. Con Argo Zaino trova da solo la cartella dell'anno dal codice scuola; con gli altri registri, o se la scuola le pubblica altrove, nel profilo si incolla l'indirizzo della pagina. Ogni circolare ha numero, data, etichette (sciopero, uscite, assemblea…), il PDF da aprire e un segno se nomina la tua classe; si possono cercare e filtrare per classe. Le nuove hanno il puntino come voti e verifiche. Si aggiornano con «Aggiorna»: se il sito delle circolari non risponde, il resto si aggiorna lo stesso.

## 0.6.3

- **Sul PC la pagina respira**: nella scheda «Oggi» verifiche e voti, l'elenco più lungo, stavano nella colonna più stretta e andavano a capo di continuo. Ora hanno la colonna più larga, e su uno schermo medio vanno sotto a tutta larghezza. La pagina arriva a 1480 pixel invece di 1280, e titolo, «Profili» e «Aggiorna» restano in cima mentre scorri. Sul telefono non cambia niente.
- Sotto gli avvisi non compare più una striscia azzurra vuota.

## 0.6.2

Dati di accesso giusti rifiutati, o «dati non validi» che compariva a caso: le cause trovate e sistemate.

- **I dati si provano quando salvi il profilo**: Zaino entra subito nel registro e, se i dati sono sbagliati, lo dice lì nel modulo con le parole del registro (per Argo: «Username e/o password non validi»), senza salvare. Prima il profilo si salvava comunque e l'errore arrivava solo al primo «Aggiorna». Se il registro non risponde, il profilo si salva lo stesso con un avviso; se il registro sbaglia a rifiutare c'è «Salva senza provare».
- **«Login rifiutato» solo quando lo è davvero**: prima qualsiasi pagina inattesa di Argo (manutenzione, errore del server, troppi tentativi) diventava «controlla codice scuola, utente e password». Ora quei casi dicono «riprova tra poco», e Zaino riprova già una volta da solo. Lo stesso per Nuvola e ClasseViva.
- **Campi scritti dal telefono**: niente maiuscola automatica né correttore su codice scuola, nome utente e password («Mario.rossi» al posto di «mario.rossi»). Il codice scuola va da solo in maiuscolo e senza spazi, e spariscono gli spazi e i caratteri invisibili che arrivano copiando e incollando. Se la password viene rifiutata e ha uno spazio di troppo alla fine, Zaino la riprova senza. Con «Mostra» si vede la password che hai scritto.
- **Password sparite dal portachiavi**: su alcuni Linux il portachiavi accetta la password e poi non la restituisce (bloccato, o di un'altra sessione). Ora Zaino la rilegge subito e, se serve, la tiene nel file del profilo, leggibile solo dal tuo utente. Se una password manca, il messaggio dice perché: portachiavi bloccato, chiave del telefono cambiata dopo un ripristino, oppure mai salvata. `zaino.exe` ritrova il Gestione credenziali di Windows anche quando PyInstaller ne perde le tracce.
- **Antivirus e reti delle scuole**: su Windows e macOS i certificati per le connessioni sicure si prendono dal sistema, come fa il browser (libreria `truststore`). Con un antivirus che controlla le connessioni HTTPS, o con la rete della scuola, prima il browser apriva il registro e Zaino no.
- **`--diagnosi`**: `avvia.bat --diagnosi` (o `./avvia.sh --diagnosi`, `zaino.exe --diagnosi`) controlla cartella dei dati, portachiavi, orologio, connessione con ogni registro e accesso di ogni profilo, e per ogni problema dice cosa fare. Non mostra password né nomi utente.
- **Prove riorganizzate** nella cartella `prove/`: girano in una cartella temporanea, senza Internet e senza il portachiavi del sistema, e i server di prova usano una porta libera qualsiasi (prima porte fisse, che su alcune macchine potevano essere occupate). 22 prove nuove sull'accesso.

## 0.6.1

- **Il tuo orario, anche senza WebUntis**: se il profilo non ha WebUntis, dalla scheda «Orario» puoi scrivere le ore della settimana a mano, con «Scrivi il tuo orario». Si aggiunge un'ora alla volta oppure si copia un giorno su quello dopo; poi l'orario si cambia con «Modifica l'orario». Sta nel profilo, quindi passa anche al telefono con la sincronizzazione.
- **Ore doppie**: quando WebUntis scrive un'ora come «Italiano-Storia», toccala nella scheda «Orario» e scegli quale materia è. La scelta vale per quel giorno della settimana e quell'ora, tutte le settimane. Se invece vuoi lasciarla com'è, c'è «Tutte e due».
- **Limite di assenze sull'orario vero**: il 25% ora si calcola sulle ore settimanali del tuo orario, di WebUntis o scritto a mano, e la scheda «Assenze» lo dice. Senza orario resta la stima di 32 ore di `config.py`.
- **Argo, «Login rifiutato» con le credenziali giuste**: dopo il login Argo ora mostra una pagina «Accesso completato» con il pulsante «Continua», invece di passare subito all'app. Zaino la scambiava per un rifiuto e non scaricava nulla; ora prosegue da solo.

## 0.6.0

- **Zaino per Windows è un programma vero**: nelle Release c'è `zaino.exe`, da scaricare e aprire con un doppio clic. Non serve installare Python. Profili e dati stanno in `%APPDATA%\Zaino`; se metti `zaino.exe` nella cartella di una versione precedente, al primo avvio li porta lì da solo. La prima volta Windows può dire «Windows ha protetto il PC»: *Ulteriori informazioni → Esegui comunque* (il programma non ha una firma a pagamento).
- **Aggiornamenti**: una volta al giorno Zaino controlla se c'è una versione nuova e, se c'è, te lo dice in alto con «Aggiorna ora» e «Più tardi». Non scarica niente da solo. Con `zaino.exe` «Aggiorna ora» scarica la versione nuova, ne controlla l'impronta SHA-256, si sostituisce e si riapre. Da Profili → Aggiornamenti puoi controllare subito o spegnere il controllo automatico.
- Le Release hanno due file da scaricare: `zaino.exe` per Windows e l'APK per Android. Li costruisce GitHub quando si pubblica la Release.

## 0.5.1

- **ClasseViva, compiti**: Spaggiari ha spostato i compiti nella nuova sezione «Compiti», che l'API dell'app non mette più nell'agenda: si vedevano solo quelli che alcuni prof scrivono ancora lì. Ora Zaino li legge dall'API del sito web.spaggiari.eu (un secondo accesso, con le stesse credenziali), insieme alla data in cui sono stati assegnati. Un compito presente in tutti e due i posti compare una volta sola. Se il sito non risponde il resto si aggiorna lo stesso: restano i compiti letti l'ultima volta e compare un avviso. Percorsi e campi vengono da [open-viva/endpoints](https://github.com/open-viva/endpoints).
- **Struttura dei dati per le segnalazioni**: il comando è `avvia.bat --dump` su Windows e `./avvia.sh --dump` su Linux e macOS, da un terminale aperto nella cartella del programma. `py main.py --dump`, indicato finora nel README, nella guida e nel modulo delle issue, non trova le librerie dell'app, che dalla 0.2.1 stanno in `.venv`.

## 0.5.0

Prima versione stabile: tutta l'interfaccia è stata ridisegnata, scheda per scheda.

- **Nuovo nome: Zaino** (prima «Parser Compiti», e «Registro» in cima alla pagina e sul telefono). Sul telefono l'app è firmata con una chiave nuova: chi ha la 0.2 la disinstalla una volta e installa la 0.5; profili, password e spunte tornano dal PC con la sincronizzazione.

- **Scheda «Oggi» ridisegnata**:
  - in alto quattro numeri: compiti da fare, verifiche della settimana, giorni alla prossima verifica, media generale;
  - nel riquadro «Adesso» un conto alla rovescia che scorre secondo per secondo e una barra a tacche (una ogni 5 minuti di lezione) al posto dell'anello;
  - l'orario ha il riassunto della giornata («5 ore · 1 supplenza · 1 annullata») e accanto a ogni ora se è fatta, quanto manca o cosa è cambiato;
  - barre di avanzamento per i compiti del giorno dopo e sotto ogni voto recente;
  - sul PC la scheda si divide in tre colonne.
- **Menu nuovo**: sul PC è una barra laterale con le icone; sul telefono una barra fissa in basso con tutte le sezioni, sempre a portata di pollice.
- **Scheda «Voti» ridisegnata**:
  - «Cosa fare adesso»: le materie sotto il 6, quelle in calo e le verifiche della settimana nelle materie in bilico, con il voto che serve e un collegamento al simulatore;
  - una scheda per materia al posto della tabella: media, mini-grafico degli ultimi voti, andamento, scritto/orale/pratico, minimo e massimo, quanto serve per il 6;
  - il simulatore diventa «Che voto mi serve?»: tocchi materia e voto e vedi subito come cambiano le medie; si possono ancora impilare più voti ipotetici;
  - grafici, elenco di tutti i voti e consigli completi restano, in sezioni che si aprono con un tocco.
- **Scheda «Agenda» ridisegnata**: un calendario del mese con un puntino colorato per ogni impegno (verifica, compito, variazione d'orario, promemoria; sul PC i nomi delle materie). Tocchi un giorno e accanto vedi cosa c'è, con i compiti da spuntare. Si può andare ai mesi successivi e tornare a oggi. Gli elenchi completi e il testo per Google Calendar restano, in sezioni che si aprono con un tocco.
- **Scheda «Compiti» ridisegnata**: la settimana come un planner. Sul PC una colonna per giorno con i compiti da spuntare («Libero 🎉» se non c'è niente); sul telefono una striscia di giorni da toccare, con i puntini per i compiti, e sotto l'elenco del giorno scelto. Le frecce cambiano settimana; la domenica compare solo se c'è qualcosa da consegnare. Restano la ricerca, «Nascondi i fatti», il PDF, gli scaduti, la mappa dell'andamento e l'elenco completo (in una sezione che si apre con un tocco).
- **Scheda «Orario» ridisegnata**: la settimana sta tutta nello schermo anche sul telefono, senza scorrere di lato (sigle delle materie sul telefono, nomi interi sul PC). Ogni materia ha il suo colore; oggi e l'ora in corso sono evidenziati, le ore passate sbiadite, le variazioni hanno un bordo e un puntino. Tocchi un'ora e sotto vedi aula, docente e cosa è cambiato. Le variazioni della settimana diventano schede «Cosa cambia» (accanto alla griglia sul PC). Restano la scelta della settimana e il PDF.
- **Scheda «Carico di lavoro» ridisegnata**: in alto quanto lavoro c'è questa settimana rispetto alla media; i prossimi 14 giorni a colpo d'occhio, con un pallino per ogni compito e verifica e in rosso i giorni pieni (tocchi un giorno e vedi cosa c'è, con i compiti da spuntare); i giorni pieni in arrivo con le materie e un consiglio; da quali materie o docenti arriva il lavoro. I grafici restano, in sezioni che si aprono con un tocco.
- **Scheda «Assenze» ridisegnata**: in cima quante ore puoi ancora perdere (anche in giorni di scuola), con una barra a tacche che diventa rossa dall'80% del limite e la previsione a fine anno al ritmo di adesso. Poi i numeri, le assenze e i ritardi da giustificare, gli ultimi eventi e le ore perse per materia. Il grafico per mese e la tabella completa restano, in sezioni che si aprono con un tocco.
- **Tolta la scheda «Studio»** (il piano di studio in 4 passi prima delle verifiche), con «Da studiare oggi» nella scheda Oggi e l'opzione nel testo per Google Calendar: il menu passa da 8 a 7 sezioni. Le verifiche restano in Oggi, Agenda e Voti.
- Tutti i temi vestono il nuovo disegno.
- **Guida.pdf rifatta** da capo per la 0.5: schede nuove, telefono, ClasseViva, temi. Si rigenera con `py strumenti/guida.py`.

## 0.2.1-beta

- **Linux e macOS**: nuovo `avvia.sh`. Su tutti e tre i sistemi lo script di avvio (`avvia.bat` su Windows) prepara da solo, al primo avvio, un ambiente Python nella cartella `.venv` con le librerie giuste: niente più `pip install` a mano, e su Debian e Ubuntu recenti non si scontra con il Python del sistema. Controlla anche che ci sia Python 3.12 o successivo.
- **Sincronizzazione col telefono**:
  - su Linux, dopo averla disattivata non si riusciva a riattivarla senza riavviare l'app;
  - su macOS «Attiva» restava bloccato per più di un minuto.
- I test automatici ora girano su Windows, Linux e macOS.

## 0.2.0-beta

- **ClasseViva, account con più studenti** (per esempio un genitore con due figli): dopo il primo «Aggiorna», nel profilo compare «Studente da mostrare» per scegliere quale figlio vedere. La scelta passa anche al telefono con la sincronizzazione. Da provare su account veri ([#6](https://github.com/Double-bited-Hamburger/parser-compiti/issues/6)).
- **Nuvola**: le date dei voti si calcolano sempre nell'ora italiana, anche se il computer o il telefono è impostato su un altro fuso orario (prima un voto di mezzanotte poteva finire al giorno prima).
- APK Android scaricabile direttamente dal README e dalle Release, con impronta SHA-256.

## 0.1.0-beta

Prima versione pubblica.

- Registri: Argo didUP, Nuvola e, sperimentale, **ClasseViva** (Spaggiari). Orario da WebUntis.
- Schede: oggi, agenda, compiti da spuntare, studio, orario con variazioni, voti con grafici e simulatore, carico di lavoro, assenze. PDF della settimana e dei compiti.
- Più profili, con la panoramica di tutti insieme.
- App Android con notifiche e widget, sincronizzata con il PC in Wi‑Fi.
- **100% locale**: rimossa la vecchia modalità «sito» online. Il programma gira solo sul PC o sul telefono.
- Sicurezza:
  - la pagina sul PC risponde solo con il gettone segreto dato all'avvio, così gli altri programmi non leggono dati né codice di abbinamento;
  - i messaggi della sincronizzazione valgono una volta sola e per 15 minuti;
  - al massimo due sincronizzazioni contemporanee;
  - portachiavi del sistema anche su Linux e macOS;
  - dipendenze con versioni fisse.
