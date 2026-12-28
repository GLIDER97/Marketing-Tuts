# Trial: 3D people (28 December 2026)

A test only, asked for by the owner. It is **not** the approved style and must not go to `main` before the owner says so. The finished reels and `parts/` are not changed.

The opening of reel 3 (`viral/sheesha/`, same voice, no new cost) with रिया as a real 3D person, her own acting, camera and stereo sound.

| File | What it does |
|---|---|
| `sculpt.py` | sculpts the person from smooth shapes (4 seconds) |
| `riya.js` | moves her: face, eyes, mouth, arms, earrings, loose hair |
| `scene.js` | makeup room, mirror with a second room behind it, bulbs, light, lens |
| `main.js` | acting, camera, captions, the flying brush |
| `lips.py` | the mouth follows the loudness of the real voice |
| `mix.py` | voice, stereo effects, music |
| `test.mjs` | the person from all sides |

Order, from the main folder: `python3 -m venv .venv && .venv/bin/pip install numpy scipy scikit-image`, `npm install` in `look-test/`, `python3 parts/voice.py viral/sheesha` (all lines are saved, so 0 letters to pay), `python3 parts/timing.py viral/sheesha`, `.venv/bin/python style-3d/sculpt.py`, `.venv/bin/python style-3d/lips.py`, `node parts/render.mjs style-3d check`, `node parts/render.mjs style-3d`, `.venv/bin/python style-3d/mix.py`.

The repository `codesiddhant/3d-animator-lite` was read, nothing was copied: it makes no people, faces or sound, and its licence forbids passing on any of its files, while this repository is public.

**Measured:** 30 minutes from the owner's yes to the finished 7 seconds, sculpting and all new code included. Drawing: 270 seconds for 7 seconds of film, so about 39 seconds for 1 second (the drawn 2D style needs about 4). A 75-second reel would draw for about 48 minutes in the background. Voice above music and effects: 11.7 dB or more. Sent to the owner, their word is open.
