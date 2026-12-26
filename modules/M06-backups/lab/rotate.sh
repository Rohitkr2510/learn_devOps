#!/usr/bin/env bash
set -eu
# Only operate in a fresh child directory, even if run outside the launcher.
mkdir rotation
cd rotation
echo old > backup.0
for version in one two; do
  if [[ -f run.log ]]; then mv run.log run.log.1; fi
  echo "version $version" > task
  if [[ $version == one ]]; then cp task backup.1; else cp task backup.2; fi
  echo "saved version $version" > run.log
done
case "$1" in
  1) rm backup.2 ;;
  2) rm backup.0 ;;
  3) rm backup.1 backup.2 ;;
esac
