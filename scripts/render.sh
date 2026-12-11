#!/usr/bin/env bash
# Costruisce il sito e i libri Quarto e mette i libri dentro _site/books/.
# Il sito (progetto website) e ogni libro (progetto book) sono progetti
# Quarto separati: si renderizzano uno per volta e poi si uniscono.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> Sito"
quarto render

for libro in books/*/; do
  nome=$(basename "$libro")
  [ -f "$libro/_quarto.yml" ] || continue
  echo "==> Libro: $nome"
  quarto render "$libro"
  rm -rf "_site/books/$nome"
  mkdir -p _site/books
  cp -r "$libro/_book" "_site/books/$nome"
done

echo "==> Fatto: apri _site/index.html"
