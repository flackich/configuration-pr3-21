#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
mode="$1"
shift
exec python3 -m "src.$mode" "$@"
