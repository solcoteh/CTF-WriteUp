#!/usr/bin/env bash
set -euo pipefail

# GPG password supplied by the challenge:
#   drweb
gpg --batch --yes --pinentry-mode loopback \
  --passphrase 'drweb' \
  -o stage1_decrypted.tar.gz \
  -d EMUtreshka.tar.gz

mkdir -p stage1_extracted
tar -xzf stage1_decrypted.tar.gz -C stage1_extracted
file stage1_extracted/emutreshka
readelf -h stage1_extracted/emutreshka
