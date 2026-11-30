#!/bin/sh
# Smoke test: build the headless test image, run the unit tests, check the container is non-root.
set -eu

IMG="${IMG:-voice-assistant-tests:local}"

[ "${SKIP_BUILD:-0}" = "1" ] || docker build -t "$IMG" .

out="$(docker run --rm "$IMG" 2>&1)" || { echo "FAIL: unit tests"; printf '%s\n' "$out" | tail -30; exit 1; }
printf '%s\n' "$out" | tail -4
printf '%s\n' "$out" | grep -q "^OK" || { echo "FAIL: tests did not report OK"; exit 1; }

uid="$(docker run --rm --entrypoint id "$IMG" -u)"
[ "$uid" != "0" ] || { echo "FAIL: container runs as root"; exit 1; }

echo "PASS: smoke test (uid=$uid)"
