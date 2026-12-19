#!/usr/bin/env bash
# Usage: scripts/install-oasdiff.sh <target directory>
# Downloads oasdiff OASDIFF_VERSION and unpacks it only when the archive matches OASDIFF_SHA256.
set -euo pipefail
archive=$(mktemp)
curl -sSfL -o "$archive" "https://github.com/oasdiff/oasdiff/releases/download/v${OASDIFF_VERSION}/oasdiff_${OASDIFF_VERSION}_linux_amd64.tar.gz"
echo "$OASDIFF_SHA256  $archive" | sha256sum --check --strict
tar -xzf "$archive" -C "$1" oasdiff
