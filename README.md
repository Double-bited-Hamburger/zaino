<div align="center">

<img src=".github/logo.svg" alt="" width="96" height="96">

# Zaino

**Il registro elettronico e l'orario della classe in un'unica app, per studenti.**<br>
Argo · Nuvola · ClasseViva · WebUntis, sul PC e sul telefono. Tutto in locale.

[![Versione](https://img.shields.io/github/v/release/Double-bited-Hamburger/zaino?label=versione&color=2A78D6)](../../releases/latest)
[![Test](https://github.com/Double-bited-Hamburger/zaino/actions/workflows/test.yml/badge.svg)](../../actions/workflows/test.yml)
![PC: Windows, Linux, macOS](https://img.shields.io/badge/PC-Windows%20%C2%B7%20Linux%20%C2%B7%20macOS-555)
![Android 7+](https://img.shields.io/badge/Android-7%2B-3DDC84?logo=android&logoColor=white)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
[![Licenza MIT](https://img.shields.io/badge/licenza-MIT-blue)](LICENSE)

**[🪟 Scarica per Windows](https://github.com/Double-bited-Hamburger/zaino/releases/download/0.8.1/zaino.exe)** &nbsp;·&nbsp; **[📱 Scarica per Android](https://github.com/Double-bited-Hamburger/zaino/releases/download/0.8.1/zaino-0.8.1.apk)** &nbsp;·&nbsp; **[💻 Linux e macOS](#-installazione-sul-pc)** &nbsp;·&nbsp; **[📖 Guida (PDF)](Guida.pdf)**

</div>

## ✨ Cosa fa

Zaino (prima si chiamava «Parser Compiti») legge il registro elettronico della scuola e l'orario WebUntis, e li mette insieme in un'unica pagina con tre voci, uguali su PC e telefono:

- ☀️ **Oggi**: come va (media, compiti per domani, verifiche, ore di assenza rimaste), la lezione in corso col conto alla rovescia e cosa mettere nello zaino;
- 📅 **Diario**: il calendario del mese; tocchi un giorno e vedi compiti, verifiche e variazioni d'orario;
- ☰ **Menu**: tutto il resto, in riquadri grandi:
  - 📊 **Voti**: medie, grafici e il simulatore «Che voto mi serve?»;
  - 🕒 **Orario**: la settimana a blocchi come in Untis, con supplenze, ore annullate e cambi d'aula;
  - ✅ **Tutti i compiti**: la settimana come un planner, con la ricerca in tutto l'anno;
  - 📰 **Circolari**: le ultime circolari della scuola, dal sito pubblico, con quelle della tua classe in evidenza;
  - 🚸 **Assenze**: quante ore puoi ancora perdere rispetto al limite annuale;
  - 🏋️ **Carico di lavoro**: i giorni pieni in arrivo e da quali materie arriva il lavoro.

E inoltre:

- 🔔 **notifiche e widget** sul telefono, per nuovi voti, verifiche, compiti e cambi d'orario;
- 🔄 **PC e telefono sincronizzati** in Wi‑Fi, senza passare da Internet;
- 👥 **più profili**, per esempio per fratelli;
- 🎨 **sei temi**: Automatico, Chiaro, Scuro, Quaderno, Terminale e Nothing, con icone per ogni materia e Zaino, la mascotte.

## 📥 Scarica

| | |
| --- | --- |
| 🪟 **Windows** | **[Scarica zaino.exe (0.8.1)](https://github.com/Double-bited-Hamburger/zaino/releases/download/0.8.1/zaino.exe)** e aprilo con un doppio clic: non serve installare niente. Si aggiorna da solo, chiedendoti prima. |
| 📱 **Android** | **[Scarica l'APK (0.8.1)](https://github.com/Double-bited-Hamburger/zaino/releases/download/0.8.1/zaino-0.8.1.apk)**: aprilo dal telefono e consenti l'installazione. Serve Android 7 o successivo. Poi si aggiorna dall'app, chiedendoti prima. |
| 💻 **Linux e macOS** (o Windows con Python) | Scarica il codice dalla [pagina della versione](../../releases/tag/0.8.1) («Source code (zip)») e segui [Installazione sul PC](#-installazione-sul-pc). |

> [!WARNING]
> Installa l'APK solo dalle [Release](../../releases), dove ogni versione ha la sua impronta SHA-256: uno preso altrove potrebbe essere stato modificato per rubare le password.

> [!NOTE]
> Progetto non ufficiale, fatto da uno studente. Non è affiliato né approvato da Argo Software, Madisoft, Gruppo Spaggiari Parma o Untis. Usa le stesse API delle app ufficiali per le famiglie, **solo in lettura**: sul registro non modifica nulla.

## 🔒 100% locale

Il programma gira solo sul tuo dispositivo. Non esiste un server del progetto, non ci sono account, statistiche d'uso, pubblicità o script esterni (la pagina ha una Content-Security-Policy che vieta di caricare qualunque cosa da fuori).

Si collega soltanto a:

| | A chi | Perché |
| :-: | --- | --- |
| 🏫 | Il registro del tuo profilo: `portaleargo.it`, `nuvola.madisoft.it` oppure `web.spaggiari.eu` | per scaricare i tuoi dati con le tue credenziali |
| 🕒 | `*.webuntis.com` (facoltativo) | per l'orario della classe, in accesso anonimo |
| 🍎 | `itunes.apple.com` (solo per Argo) | per leggere il numero di versione dell'app Argo, che Argo richiede; non riceve dati tuoi |
| 📦 | `github.com` (si può spegnere) | per controllare una volta al giorno se c'è una versione nuova e scaricarla quando lo chiedi |
| 🏠 | Il tuo PC o telefono, nella rete di casa (facoltativo) | per la sincronizzazione, cifrata, che non passa da Internet |

🔑 Le password dei registri restano sul dispositivo:
- **sul PC** nel portachiavi del sistema (su Windows il Gestione credenziali);
- **sul telefono** cifrate, con una chiave custodita dall'Android Keystore; l'app è esclusa dai backup.

## 🏫 Registri supportati

| Registro | Stato |
| --- | --- |
| Argo didUP | 🟢 stabile |
| Nuvola (Madisoft) | 🟢 stabile, per studenti e tutori |
| ClasseViva (Spaggiari) | 🟡 **sperimentale**: va provato su account veri ([cerchiamo tester](../../issues)) |
| Axios, Mastercom, altri | ⚪ non ancora: chiedili con una [issue](../../issues/new/choose) |

🕒 Orario: WebUntis. Se la tua scuola usa altro, apri una issue.

## 💻 Installazione sul PC

**Windows**: scarica **[zaino.exe](https://github.com/Double-bited-Hamburger/zaino/releases/download/0.8.1/zaino.exe)** e aprilo con un doppio clic. Non serve Python. Profili e dati stanno in `%APPDATA%\Zaino`. Quando esce una versione nuova Zaino te lo dice in alto («Aggiorna ora» / «Più tardi») e, se vuoi, si aggiorna da solo; da Profili → Aggiornamenti puoi controllare quando vuoi o spegnere il controllo.

> [!NOTE]
> La prima volta Windows può mostrare «Windows ha protetto il PC», perché il programma non ha una firma a pagamento: clicca *Ulteriori informazioni* → *Esegui comunque*. L'impronta SHA-256 di ogni versione è nel file `zaino.exe.sha256` della Release.

**Linux e macOS** (o Windows, se preferisci partire dal codice). Serve [Python](https://www.python.org/downloads/) 3.12 o successivo.

1. ⬇️ Scarica il codice dalla [pagina della versione](../../releases/tag/0.8.1) («Source code (zip)») e scompattalo in una cartella.
2. ▶️ Avvialo:
   - **Windows**: doppio clic su `avvia.bat`;
   - **Linux e macOS**: da un terminale aperto nella cartella, `./avvia.sh` (oppure `sh avvia.sh`).

> [!TIP]
> La prima volta prepara nella sottocartella `.venv` un ambiente Python tutto suo, con le librerie che gli servono: ci vuole qualche minuto e serve Internet. Non installa nulla nel sistema e non tocca gli altri programmi Python. Dalla volta dopo parte subito; dopo un aggiornamento reinstalla da solo le librerie se sono cambiate. Per disinstallare basta cancellare la cartella.

Si apre il browser con la pagina dell'app; la finestra del terminale deve restare aperta mentre la usi. Al primo avvio crei un profilo (registro, utente, password, e facoltativamente la scuola WebUntis). Puoi avere più profili, per esempio per fratelli.

La pagina risponde solo al collegamento che apre lo script di avvio, che contiene un gettone segreto: gli altri programmi del computer e gli altri utenti non possono leggere i tuoi dati. Se apri a mano `http://127.0.0.1:8765` vedrai un messaggio che ti chiede di usare `zaino.exe`, `avvia.bat` o `avvia.sh`.

Altre opzioni: `avvia.bat --help` oppure `./avvia.sh --help`.

<details>
<summary><b>🧯 Se non parte</b></summary>

- *Debian e Ubuntu*: se dice che non riesce a creare l'ambiente Python, installa prima `sudo apt install python3-venv`. Ubuntu 22.04 ha Python 3.10, troppo vecchio: serve Ubuntu 24.04 o un Python più recente.
- *macOS*: il `python3` che arriva con gli strumenti di Xcode è troppo vecchio; installa Python da [python.org](https://www.python.org/downloads/) o con Homebrew (`brew install python`).
- *Linux*: le password vanno nel portachiavi del sistema (GNOME Portachiavi o KWallet). Se non c'è, il programma lo dice all'avvio e le tiene in un file della cartella `profili`.

</details>

## 📱 App Android

L'APK già pronto si scarica dalla sezione [Scarica](#-scarica) qui sopra. In [ANDROID.md](ANDROID.md) c'è come installarlo, come costruirlo da te e come sincronizzarlo con il PC.

## ⚙️ Impostazioni

`config.py` raccoglie le cose personalizzabili a mano: parole che fanno riconoscere una verifica, nomi brevi delle materie, ore settimanali per il calcolo delle assenze, materie dell'orario da nascondere.

Per cambiarle senza toccare `config.py`, crea accanto un file `config_locale.py` con le sole voci che vuoi diverse. È escluso dal repository, quindi resta tuo anche quando aggiorni il programma. Per esempio:

```python
# config_locale.py
ORE_SETTIMANALI = 30
```

## 💬 Feedback, problemi, nuovi registri

Tutto passa dalle [issue](../../issues/new/choose): 🐛 segnalazioni di errori, 💡 idee, 🏫 richieste di nuovi registri o orari.

> [!IMPORTANT]
> **Non incollare mai password, voti o nomi** nelle issue.

<details>
<summary><b>🩺 L'app rifiuta i miei dati, ma sono giusti</b></summary>

Quando salvi un profilo, Zaino prova subito i dati con il registro e ti dice cosa non va. Se non basta, dal terminale aperto nella cartella del programma:
- **Windows**: `avvia.bat --diagnosi` (oppure `zaino.exe --diagnosi`);
- **Linux e macOS**: `./avvia.sh --diagnosi`.

Controlla una cosa alla volta (cartella dei dati, portachiavi delle password, orologio, connessione con ogni registro, accesso di ogni profilo) e per ogni problema dice cosa fare. Non mostra password, e copre nomi, scuola e nome utente: il risultato si può incollare in una issue.

</details>

<details>
<summary><b>🧩 Allegare la struttura dei dati</b> (per ClasseViva o un registro nuovo)</summary>

L'app può scaricare i dati del profilo e stamparne **solo la struttura** (nomi dei campi e tipi, nessun contenuto). Si fa sul PC, da un terminale aperto nella cartella del programma:
- **Windows**: `avvia.bat --dump` (per aprire il terminale lì: in Esplora file entra nella cartella, scrivi `cmd` nella barra dell'indirizzo e premi Invio);
- **Linux e macOS**: `./avvia.sh --dump`.

Con più profili aggiungi il nome, per esempio `avvia.bat --dump Mario`; senza nome usa l'ultimo aperto. Rileggi comunque l'output prima di incollarlo.

</details>

🛡️ Per un problema di sicurezza non aprire una issue pubblica: vedi [SECURITY.md](SECURITY.md).

## 🛠️ Sviluppo

```
py -m unittest
```

Le prove stanno in `prove/` (una prova sola: `py -m unittest prove.test_accesso`). Girano in una cartella temporanea, senza Internet e senza il portachiavi del sistema: non toccano i tuoi profili, il `.env` o le password salvate. Una prova che prova a collegarsi a un sito vero fallisce.

| File | Cosa fa |
| --- | --- |
| `main.py` | avvia l'app |
| `server.py` | il server locale, che ascolta solo su 127.0.0.1 |
| `argo_client.py`, `nuvola_client.py`, `classeviva_client.py` | scaricano dai registri |
| `nuvola_adatta.py`, `classeviva_adatta.py` | portano i dati di Nuvola e ClasseViva nella forma di quelli di Argo |
| `parser.py`, `stats.py` | estrazione e calcoli |
| `sincronizza.py` | lo scambio con il telefono |
| `diagnosi.py` | il controllo di `--diagnosi` |
| `prove/` | le prove (`aiuti.py`: profili finti, cartella pulita, server su una porta libera) |
| `web/`, `android/` | la pagina e l'app Android |
| `strumenti/guida.py` | rigenera `Guida.pdf` (serve ReportLab) |

## 📄 Licenza

[MIT](LICENSE). Il carattere Nunito incluso nell'app ha la sua licenza (SIL Open Font License): vedi [LICENZE-TERZE.md](LICENZE-TERZE.md).

<div align="center">
<sub>Fatto da uno studente, per studenti 🎒</sub>
</div>
