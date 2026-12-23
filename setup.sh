#!/usr/bin/env bash
# Gets a fresh machine ready. Run once per new session; installs only inside this folder, plus two system sound tools.
set -euo pipefail
cd "$(dirname "$0")"
need=(); command -v ffmpeg >/dev/null || need+=(ffmpeg); command -v fluidsynth >/dev/null || need+=(fluidsynth)
[ -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ] || need+=(fluid-soundfont-gm)
if [ ${#need[@]} -gt 0 ]; then apt-get update -qq || true; apt-get install -y -qq "${need[@]}" >/dev/null; fi
npm ci --silent --no-audit --no-fund
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q numpy==2.5.5 mido==1.3.3 pillow==13.0.0
node -e "require.resolve('playwright',{paths:['/']})" 2>/dev/null || [ -d node_modules/playwright ] || { echo "Playwright with Chromium is needed (cloud sessions already have it)."; exit 1; }
echo Ready.
