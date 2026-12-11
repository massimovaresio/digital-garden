"""Funzioni usate dalle pagine del libro per mostrare ed eseguire i programmi.

Le pagine leggono i file da ``codice/`` e li eseguono al momento del render
(con ``freeze: auto`` i risultati restano salvati in ``_freeze/``): così il
codice e l'output mostrati coincidono sempre con i file scaricabili.
"""

import os
import sys

sys.dont_write_bytecode = True  # niente __pycache__ dentro codice/ (viene pubblicata)
import re
import subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
CODICE = os.path.join(BASE, "codice")

LINGUAGGI = {".lp": "prolog", ".pl": "prolog", ".py": "python", ".txt": "text"}


def _blocco(testo, lingua="text"):
    return f"\n```{lingua}\n{testo.rstrip()}\n```\n"


def mostra(percorso, titolo=True):
    """Stampa il contenuto di codice/<percorso> con il link per scaricarlo."""
    pieno = os.path.join(CODICE, percorso)
    with open(pieno, encoding="utf-8") as f:
        testo = f.read()
    lingua = LINGUAGGI.get(os.path.splitext(percorso)[1], "text")
    nome = os.path.basename(percorso)
    out = ""
    if titolo:
        out += f"\n**File `{nome}`** · [scarica](codice/{percorso}){{download=\"{nome}\"}}\n"
    out += _blocco(testo, lingua)
    print(out)


def _pulisci_clingo(testo):
    righe = []
    for r in testo.splitlines():
        if re.match(r"^(pyclingo|clingo|clingcon) version", r):
            continue
        if r.startswith("Reading from") or r.startswith("Solving..."):
            continue
        if re.match(r"^(Time|CPU Time|Calls)\s*:", r):
            continue
        r = re.sub(r"^(Answer: \d+) \(Time: [0-9.]+s\)", r"\1", r)
        righe.append(r)
    while righe and not righe[-1].strip():
        righe.pop()
    return "\n".join(righe)


def clingo(cartella, argomenti, mostra_comando=True, programma="clingo"):
    """Esegue clingo (o clingcon) nella cartella codice/<cartella>."""
    cwd = os.path.join(CODICE, cartella)
    cmd = f"{programma} {argomenti}"
    p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    testo = _pulisci_clingo(p.stdout)
    errori = [r for r in p.stderr.splitlines() if "error" in r.lower()]
    if errori:
        testo += "\n" + "\n".join(errori)
    out = ""
    if mostra_comando:
        out += _blocco(f"$ {cmd}", "bash")
    out += _blocco(testo, "text")
    print(out)


def prolog(cartella, file, domande, mostra_comando=True, attesa=10):
    """Esegue con SWI-Prolog le domande indicate e stampa le risposte.

    Il formato imita quello dell'interprete: le risposte sono separate da
    ``;`` con gli eventuali vincoli residui; ``false.`` se non ce ne sono.
    Una domanda può essere una coppia ``(testo, n)`` per mostrare solo le
    prime ``n`` risposte. Se l'esecuzione non termina entro ``attesa``
    secondi, lo si segnala dopo le risposte già ottenute.
    """
    cwd = os.path.join(CODICE, cartella)
    righe_out = []
    for d in domande:
        d, n = (d if isinstance(d, tuple) else (d, 50))
        d = d.strip().rstrip(".")
        cmd = ["swipl", "-q", os.path.join(BASE, "_domanda.pl"), "--", file, d, str(n)]
        righe_out.append(f"?- {d}.")
        try:
            p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=attesa)
            risposta = p.stdout.rstrip()
            if not risposta:
                risposta = "ERRORE: " + p.stderr.strip()
        except subprocess.TimeoutExpired as e:
            parziale = (e.stdout or b"")
            parziale = parziale.decode() if isinstance(parziale, bytes) else parziale
            risposta = (parziale.rstrip() + " ;\n" if parziale.strip() else "")
            risposta += f"% ... nessun'altra risposta dopo {attesa} secondi: l'esecuzione non termina"
        righe_out.append(risposta)
        righe_out.append("")
    out = ""
    if mostra_comando:
        out += _blocco(f"$ swipl {file}", "bash")
    out += _blocco("\n".join(righe_out), "prolog")
    print(out)


def esegui(cartella, comando, mostra_comando=True, lingua="text"):
    """Esegue un comando qualsiasi (es. uno script Python) e ne mostra l'output."""
    cwd = os.path.join(CODICE, cartella)
    p = subprocess.run(comando, shell=True, cwd=cwd, capture_output=True, text=True)
    out = ""
    if mostra_comando:
        out += _blocco(f"$ {comando}", "bash")
    out += _blocco((p.stdout + p.stderr).rstrip(), lingua)
    print(out)
