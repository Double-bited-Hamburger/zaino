"""Aggiornamenti dell'app: controlla le Release su GitHub; zaino.exe si sostituisce con la versione nuova,
il telefono scarica l'APK e lo passa ad Android, che chiede conferma prima di installarlo.

Non scarica mai niente da solo: il controllo (una volta al giorno, se attivo) dice solo se c'è una versione nuova,
e l'installazione parte quando l'utente la chiede dalla pagina.
"""

import hashlib
import re
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

import requests

import archivio
import config

REPOSITORY = "Double-bited-Hamburger/zaino"
ULTIMA = f"https://api.github.com/repos/{REPOSITORY}/releases/latest"
TIMEOUT = 20
UN_GIORNO = 86400
RIPROVA = 3600  # se GitHub non risponde, il controllo automatico riprova dopo un'ora
MASSIMO = 300 * 1024 * 1024  # un file più grande di così non è il nostro
FILE = (Path(config.DATI_DIR) if config.DATI_DIR else Path(__file__).parent) / "cache" / "aggiornamenti.json"
_SCARICO = threading.Lock()  # un download dell'APK per volta: scrivono tutti nello stesso file


class ErroreAggiornamento(Exception):
    pass


def numeri(versione):
    """«0.5.1», «v0.2.1-beta» -> (0, 5, 1): per confrontare due versioni."""
    return tuple(int(n) for n in re.findall(r"\d+", str(versione or "").split("-")[0])[:3])


def eseguibile():
    """Il file zaino.exe in uso; None se l'app gira da Python (avvia.bat, avvia.sh) o sul telefono."""
    return Path(sys.executable) if config.EXE else None


def apk_scaricato():
    """Dove il telefono tiene l'APK in attesa di installarlo (MainActivity.kt e res/xml/percorsi.xml lo cercano lì)."""
    return FILE.parent.parent / "aggiornamenti" / "zaino.apk"


def _ultima_release():
    risposta = requests.get(ULTIMA, headers={"Accept": "application/vnd.github+json"}, timeout=TIMEOUT)
    risposta.raise_for_status()
    dati = risposta.json()
    versione = str(dati.get("tag_name") or "")
    if not numeri(versione):
        raise ValueError("versione illeggibile")
    file = {a.get("name"): a.get("browser_download_url") for a in dati.get("assets") or [] if isinstance(a, dict)}
    exe = "zaino.exe"  # senza versione nel nome: il file sul PC resta lo stesso da un aggiornamento all'altro
    apk = f"zaino-{versione}.apk"  # l'APK invece ha la versione nel nome (apk.yml)
    return {"versione": versione, "pagina": str(dati.get("html_url") or f"https://github.com/{REPOSITORY}/releases"),
            "exe": file.get(exe), "impronta": file.get(f"{exe}.sha256"),
            "apk": file.get(apk), "impronta_apk": file.get(f"{apk}.sha256")}


def stato(forza=False):
    """Versione in uso, versione nuova (se c'è) e impostazioni. Con forza=True chiede a GitHub anche se l'ha fatto da poco."""
    salvato = archivio.leggi(FILE) or {}
    if config.ANDROID:
        _pulisci_apk(salvato)
    automatico = salvato.get("automatico", True) is not False
    adesso = time.time()
    errore = None
    scaduto = adesso - (salvato.get("controllato") or 0) > UN_GIORNO and adesso - (salvato.get("tentato") or 0) > RIPROVA
    if forza or (automatico and scaduto):
        salvato["tentato"] = adesso
        try:
            salvato["ultima"] = _ultima_release()
            salvato["controllato"] = adesso
        except (requests.RequestException, ValueError):
            errore = "GitHub non è raggiungibile: riprova più tardi."
        archivio.scrivi(FILE, salvato)
    ultima = salvato.get("ultima") if isinstance(salvato.get("ultima"), dict) else None
    nuova = ultima if ultima and numeri(ultima.get("versione")) > numeri(config.VERSIONE) else None
    controllato = salvato.get("controllato")
    pacchetto = ("apk", "impronta_apk") if config.ANDROID else ("exe", "impronta")
    return {
        "disponibile": True,
        "versione": config.VERSIONE,
        "automatico": automatico,
        "controllato": datetime.fromtimestamp(controllato).isoformat(timespec="minutes") if controllato else None,
        "nuova": {"versione": nuova["versione"], "pagina": nuova["pagina"]} if nuova else None,
        # Si installano da qui zaino.exe e l'app Android; chi la avvia con Python scarica a mano la versione nuova.
        "installabile": bool(nuova and all(nuova.get(k) for k in pacchetto) and (config.ANDROID or eseguibile())),
        "exe": bool(eseguibile()),
        "telefono": config.ANDROID,
        "scaricata": bool(config.ANDROID and nuova and salvato.get("scaricata") == nuova["versione"] and apk_scaricato().is_file()),
        "errore": errore,
    }


def imposta(automatico):
    salvato = archivio.leggi(FILE) or {}
    salvato["automatico"] = bool(automatico)
    archivio.scrivi(FILE, salvato)
    return stato()


def _scarica(url, destinazione):
    """Scarica url in destinazione e restituisce l'impronta SHA-256 di ciò che è arrivato."""
    impronta, scaricati = hashlib.sha256(), 0
    with requests.get(url, stream=True, timeout=TIMEOUT) as risposta, open(destinazione, "wb") as file:
        risposta.raise_for_status()
        for pezzo in risposta.iter_content(1024 * 256):
            scaricati += len(pezzo)
            if scaricati > MASSIMO:
                raise ErroreAggiornamento("Il file scaricato è troppo grande: aggiornamento annullato.")
            impronta.update(pezzo)
            file.write(pezzo)
    return impronta.hexdigest()


def _scarica_controllato(url, url_impronta, destinazione):
    """Scarica url in destinazione; se non torna con l'impronta pubblicata non lascia niente e solleva un errore."""
    try:
        attesa = requests.get(url_impronta, timeout=TIMEOUT)
        attesa.raise_for_status()
        attesa = attesa.text.split()[0].strip().lower() if attesa.text.split() else ""
        if not re.fullmatch(r"[0-9a-f]{64}", attesa):
            raise ErroreAggiornamento("L'impronta della versione nuova è illeggibile: aggiornamento annullato.")
        if _scarica(url, destinazione) != attesa:
            raise ErroreAggiornamento("Il file scaricato non corrisponde alla sua impronta: aggiornamento annullato.")
    except requests.RequestException:  # prima di OSError, di cui è una sottoclasse
        destinazione.unlink(missing_ok=True)
        raise ErroreAggiornamento("Download non riuscito: controlla la connessione e riprova.") from None
    except (ErroreAggiornamento, OSError):
        destinazione.unlink(missing_ok=True)
        raise


def scarica_apk():
    """Sul telefono: scarica l'APK nuovo e ne controlla l'impronta. Installarlo spetta ad Android, che chiede conferma
    e rifiuta un APK firmato con una chiave diversa da quella dell'app installata."""
    with _SCARICO:
        ultima = (archivio.leggi(FILE) or {}).get("ultima") or {}
        if not config.ANDROID or not ultima.get("apk") or not ultima.get("impronta_apk") or numeri(ultima.get("versione")) <= numeri(config.VERSIONE):
            raise ErroreAggiornamento("Non c'è un aggiornamento da installare.")
        apk = apk_scaricato()
        parziale = apk.with_name("zaino.parziale")
        try:
            apk.parent.mkdir(parents=True, exist_ok=True)
            _scarica_controllato(ultima["apk"], ultima["impronta_apk"], parziale)
            parziale.replace(apk)
        except OSError:
            raise ErroreAggiornamento("Non riesco a salvare l'aggiornamento: controlla lo spazio libero sul telefono.") from None
        salvato = archivio.leggi(FILE) or {}  # riletto: nel frattempo può essere cambiato
        salvato["scaricata"] = ultima["versione"]
        archivio.scrivi(FILE, salvato)
        return ultima["versione"]


def _pulisci_apk(salvato):
    """Sul telefono: l'APK di una versione ormai installata si cancella (pesa decine di MB)."""
    if salvato.get("scaricata") and numeri(salvato["scaricata"]) <= numeri(config.VERSIONE):
        apk_scaricato().unlink(missing_ok=True)
        del salvato["scaricata"]
        archivio.scrivi(FILE, salvato)


def installa():
    """Scarica zaino.exe nuovo, ne controlla l'impronta, prende il posto di quello in uso e lo avvia.

    Il file in uso non si può sovrascrivere ma si può rinominare: diventa zaino.vecchio.exe e lo cancella
    la versione nuova all'avvio (vedi pulisci). Restituisce la versione installata; chi chiama poi chiude l'app.
    """
    exe = eseguibile()
    ultima = (archivio.leggi(FILE) or {}).get("ultima") or {}
    if not exe or not ultima.get("exe") or not ultima.get("impronta") or numeri(ultima.get("versione")) <= numeri(config.VERSIONE):
        raise ErroreAggiornamento("Non c'è un aggiornamento da installare.")
    nuovo, vecchio = exe.with_name(f"{exe.stem}.nuovo.exe"), exe.with_name(f"{exe.stem}.vecchio.exe")
    try:
        _scarica_controllato(ultima["exe"], ultima["impronta"], nuovo)
    except OSError:
        raise ErroreAggiornamento(f"Non riesco a scrivere nella cartella di {exe.name}: scarica la versione nuova dalla pagina delle Release.") from None
    try:
        vecchio.unlink(missing_ok=True)
        exe.rename(vecchio)
    except OSError:
        nuovo.unlink(missing_ok=True)
        raise ErroreAggiornamento(f"Non riesco a sostituire {exe.name}: scarica la versione nuova dalla pagina delle Release.") from None
    try:
        nuovo.rename(exe)
    except OSError:
        vecchio.rename(exe)  # si torna come prima
        nuovo.unlink(missing_ok=True)
        raise ErroreAggiornamento(f"Non riesco a sostituire {exe.name}: scarica la versione nuova dalla pagina delle Release.") from None
    subprocess.Popen([str(exe), "--dopo-aggiornamento"], creationflags=getattr(subprocess, "CREATE_NEW_CONSOLE", 0), close_fds=True)
    return ultima["versione"]


def pulisci():
    """All'avvio di zaino.exe: cancella il file della versione precedente, appena quella ha finito di chiudersi."""
    exe = eseguibile()
    if not exe:
        return

    def cancella():
        for _ in range(30):
            try:
                exe.with_name(f"{exe.stem}.vecchio.exe").unlink(missing_ok=True)
                exe.with_name(f"{exe.stem}.nuovo.exe").unlink(missing_ok=True)
                return
            except OSError:
                time.sleep(1)

    threading.Thread(target=cancella, daemon=True).start()
