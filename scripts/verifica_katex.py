"""Controlla che tutte le formule delle pagine HTML generate siano valide per KaTeX.

Nel browser Quarto chiama KaTeX con throwOnError: false, quindi una formula
sbagliata non blocca la pagina: compare in rosso, e nessuno se ne accorge
finché non la legge. Questo script estrae le formule dalle pagine
(<span class="math inline|display">) e le compila con KaTeX in Node con
throwOnError: true, segnalando:
  - gli ERRORI (formule che KaTeX non sa leggere);
  - gli AVVISI del modo strict (per esempio lettere accentate in modo
    matematico fuori da \\text), che di solito vanno corretti.

Uso:  python3 scripts/verifica_katex.py [cartella o file .html ...]
      (default: books/*/_book e _site)
Richiede Node.js. KaTeX, se manca, viene installato con npm in
~/.cache/verifica-katex (fuori dalla repo).
"""
import glob
import html
import json
import os
import re
import subprocess
import sys

CACHE = os.path.expanduser("~/.cache/verifica-katex")
SPAN = re.compile(r'<span class="math (inline|display)">(.*?)</span>', re.S)

NODE = r"""
const katex = require(process.argv[1]);
const voci = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const esito = [];
for (const v of voci) {
  const avvisi = [];
  try {
    katex.renderToString(v.tex, {
      displayMode: v.display, throwOnError: true,
      strict: (codice, messaggio) => { avvisi.push(codice + ': ' + messaggio); return 'ignore'; },
    });
  } catch (e) {
    esito.push({...v, tipo: 'ERRORE', msg: e.message});
    continue;
  }
  for (const a of avvisi) esito.push({...v, tipo: 'AVVISO', msg: a});
}
console.log(JSON.stringify(esito));
"""


def katex_js():
    percorso = os.path.join(CACHE, "node_modules", "katex")
    if not os.path.isdir(percorso):
        print("Installo KaTeX in", CACHE, file=sys.stderr)
        subprocess.run(["npm", "install", "--silent", "--prefix", CACHE, "katex"], check=True)
    return percorso


def pagine(argomenti):
    radici = argomenti or sorted(glob.glob("books/*/_book")) + ["_site"]
    for r in radici:
        if os.path.isfile(r):
            yield r
        else:
            yield from sorted(glob.glob(os.path.join(r, "**", "*.html"), recursive=True))


def main(argv):
    voci, visti = [], set()
    for p in pagine(argv):
        # la stessa pagina può comparire due volte (libro in _book e in _site/books)
        with open(p, encoding="utf-8") as f:
            testo = f.read()
        for m in SPAN.finditer(testo):
            tex = html.unescape(m.group(2))
            chiave = (os.path.basename(p), tex)
            if chiave in visti:
                continue
            visti.add(chiave)
            voci.append({"file": p, "display": m.group(1) == "display", "tex": tex})
    r = subprocess.run(["node", "-e", NODE, katex_js()], input=json.dumps(voci),
                       capture_output=True, text=True, check=True)
    esito = json.loads(r.stdout)
    for e in esito:
        print(f"{e['tipo']}  {e['file']}\n    {e['tex'].strip()[:160]}\n    {e['msg']}")
    errori = sum(e["tipo"] == "ERRORE" for e in esito)
    avvisi = len(esito) - errori
    print(f"Formule controllate: {len(voci)}; errori: {errori}; avvisi: {avvisi}")
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
