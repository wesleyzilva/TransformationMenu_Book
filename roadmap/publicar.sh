#!/bin/sh
# Publica o painel do roadmap no GitHub Pages.
# O ramo gh-pages guarda só uma cópia de roadmap/painelRoadmap.html, com o nome index.html.
# Uso, na raiz do repositório e com o main já enviado:  sh roadmap/publicar.sh
set -e
raiz=$(git rev-parse --show-toplevel)
tmp=$(mktemp -d)
git -C "$raiz" fetch -q origin "+refs/heads/gh-pages:refs/remotes/origin/gh-pages" 2>/dev/null || true
if git -C "$raiz" rev-parse -q --verify origin/gh-pages >/dev/null; then
  git -C "$raiz" worktree add -q -B gh-pages "$tmp" origin/gh-pages
else
  git -C "$raiz" worktree add -q --detach "$tmp"
  git -C "$tmp" checkout -q --orphan gh-pages
  git -C "$tmp" rm -rfq .
fi
cp "$raiz/roadmap/painelRoadmap.html" "$tmp/index.html"
touch "$tmp/.nojekyll"
git -C "$tmp" add -A
if git -C "$tmp" diff --cached --quiet; then
  echo "Nada mudou no painel: a página já está igual."
else
  git -C "$tmp" commit -q -m "Publica o painel do roadmap"
  git -C "$tmp" push -q origin gh-pages
  echo "Painel publicado no ramo gh-pages."
fi
git -C "$raiz" worktree remove --force "$tmp"
