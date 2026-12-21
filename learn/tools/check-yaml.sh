#!/usr/bin/env bash
# Checks every sensor's config (and a few combinations) with ESPHome's own validator. Needs Node and Docker.
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(mktemp -d); trap 'rm -rf "$out"' EXIT
node - "$out" <<'JS'
const fs = require('fs'), out = process.argv[2];
const src = ['sensors', 'ideas', 'combine'].map(f => fs.readFileSync(`js/${f}.js`, 'utf8')).join('\n');
const { SENSORS, IDEAS, combine } = new Function(src + '\nreturn { SENSORS, IDEAS, combine };')();
const write = (n, keys) => { const c = combine(keys); if (c.problems.length) console.log(`note: ${n}: ${c.problems.join(' ')}`); fs.writeFileSync(`${out}/${n}.yaml`, c.yaml); };
SENSORS.forEach(s => write('one-' + s.key, [s.key]));
IDEAS.forEach(i => write('idea-' + i.key, i.parts));
write('all-i2c', SENSORS.filter(s => s.bus === 'i2c').map(s => s.key));
write('two-radars', ['ld2410c', 'ld2450', 'soil', 'pir', 'hx711']);
fs.writeFileSync(`${out}/secrets.yaml`, `wifi_ssid: test\nwifi_password: testtest1\napi_key: "${Buffer.alloc(32, 7).toString('base64')}"\n`);
JS
docker run --rm -v "$out:/config" --entrypoint bash ghcr.io/esphome/esphome:stable -c '
  bad=0; for f in one-*.yaml idea-*.yaml all-*.yaml two-*.yaml; do
    if esphome config "$f" >/tmp/o 2>&1; then echo "ok   $f"; else bad=1; echo "FAIL $f"; tail -25 /tmp/o; fi
    grep -h WARNING /tmp/o | sort -u || true
  done; chmod -R a+rwX /config; exit $bad'
