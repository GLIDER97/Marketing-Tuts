#!/bin/bash
# Records real web pages for the reels with webreel, in phone size.
#   tools/record.sh <config.json> [video name]
# The first run also sets webreel up: it is safe to run again and again.
set -euo pipefail
cd "$(dirname "$0")/.."
[ $# -ge 1 ] || { echo "Usage: tools/record.sh <config.json> [video name]"; exit 2; }

[ -d node_modules/webreel ] || npm ci --ignore-scripts --no-fund --no-audit

# 1. webreel's "type" step looks for the typed words on the page and not for the box. Give it only the box.
python3 - <<'P'
p = 'node_modules/webreel/dist/lib/runner.js'
t = open(p, encoding='utf-8').read()
start = t.index('if (step.selector) {', t.index('case "type": {\n'))
old, new = 'resolveTarget(client, step)', 'resolveTarget(client, { selector: step.selector, within: step.within })'
block = t[start:start + 400]
if new not in block:
    assert block.count(old) == 1, 'webreel has changed: check the typing fix in tools/record.sh'
    open(p, 'w', encoding='utf-8').write(t[:start] + block.replace(old, new) + t[start + 400:])
P

# 2. webreel wants to download its own browser, which is blocked here. Use the one that is already installed.
dir=~/.webreel/bin/chrome-headless-shell/chrome-headless-shell-linux64
if [ -x /opt/pw-browsers/chromium ] && [ ! -e "$dir/chrome-headless-shell" ]; then
  mkdir -p "$dir"
  printf '#!/bin/sh\nexec /opt/pw-browsers/chromium --headless --no-sandbox "$@"\n' > "$dir/chrome-headless-shell"
  chmod +x "$dir/chrome-headless-shell"
fi
export FFMPEG_PATH="${FFMPEG_PATH:-$(command -v ffmpeg)}"

config=$1; shift
exec timeout 120 npx --no-install webreel record "$@" -c "$config" --verbose
