#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
mv dot-gitignore .gitignore
git init -q && git add -A && git commit -qm "Initial import"
