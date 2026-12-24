#!/usr/bin/env bash
# Regenerates src/socialapi from openapi.json. The generator replaces the whole
# package directory, so hand-written modules live in extras/ and are copied in.
set -euo pipefail
cd "$(dirname "$0")/.."
PATH="$PATH:$HOME/.local/bin" # where uv's installer puts it, for shells without a profile
# `uv pip sync` checks the hashes of the lock; `uvx` and `uv run --with-requirements` do not.
export VIRTUAL_ENV=build/tools-venv
trap 'rm -rf "$VIRTUAL_ENV"' EXIT # or the sdist picks up files from it
uv venv --quiet --clear --python 3.11 "$VIRTUAL_ENV"
uv pip sync --quiet --require-hashes scripts/tools.txt
uv run --no-project --active openapi-python-client generate \
  --path openapi.json --config openapi-python-client.yaml --custom-template-path templates --meta none \
  --output-path src/socialapi --overwrite
cp extras/*.py src/socialapi/
touch src/socialapi/py.typed
