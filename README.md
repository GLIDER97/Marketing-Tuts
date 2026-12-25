# विपुल भैया reels

Hindi business-comedy reels for [@vipulsingh_ai](https://instagram.com/vipulsingh_ai). *हँसते-हँसते धंधा सीखो.*

## Make a reel
Open Claude Code on this repository and say, for example, **"make reel 5"**. Claude follows `CLAUDE.md` and sends the MP4, cover, caption and pinned comment.

## Reels
| No. | Name | Topic (one lesson) | Comedy format | Hook | Ending | Status |
|---|---|---|---|---|---|---|
| 2 | दादी का टेस्ट | Say what you sell in one line | Oral exam | 360° SOLUTIONS, stamped फ़ेल | Comment | Script |
| 3 | छूट की बीमारी | Add value, don't cut the price | Reverse auction | "किसी ने साठ बोला?" | Share | Script |
| 4 | भूत ग्राहक | Three follow-ups, then stop | Horror film | A customer turns into a ghost | Save | Made, waiting for feedback |
| 13 | लटका हुआ कुर्ता | Three prices, not one | Autobiography of an unsold kurta | "दो साल से... लटका हुआ।" | Save | Script rejected by the owner |
| 16 | एडवांस | Ask for an advance without shame | A: a word stuck in a throat. B: a cake with nobody to eat it | "आप पिंकी हैं?" | Save | Two scripts, owner to choose |
| 17 | आधा दूल्हा | If the price goes down, say what comes out | A bridegroom gets half of everything | "मूँछ आधी है!" | Share | Made. Owner: boring, no more 2D |
| g01 | ₹1 ग़ायब | ₹1 less helps when the first digit changes | 3D crime show about one missing rupee | A chalk outline of a coin | Save | Made, waiting for feedback |
| g02 | दाम किडनैप | Write "शुरू ₹___ से", not "DM करो" | Kidnapping seen from above, tiny 3D figures | A price tag tied to a chair | Comment | Made, waiting for feedback |
| g03 | डिब्बे में कोई और था | A photo of your own product, near a window | Mystery, tiny 3D figures, the viewer is the witness | A stranger in the cake box | Save | Script, waiting for approval |

Reels with a `g` belong to the 3D series **ग्राहक ग़ायब** (cases). The list of cases is in `ideas.md`.

`reels/00-voice-options` is not a reel. It is the clip for choosing the hero's voice.

## Ideas
All 30 are in [`ideas.md`](ideas.md). The numbers there are the reel numbers. The second table says who tells each story.

## Commands
```bash
./setup.sh                                          # once on a new machine
.venv/bin/python audio/lines.py 01-name --cost      # what the voices will cost
.venv/bin/python audio/lines.py 01-name             # record the missing lines
./preview.sh 01-name 1.5,7,15                       # quick stills -> work/preview.png
./make.sh 01-name                                   # finished/01-name.mp4 and the cover
./preview.sh 01-name                                # a still of every half second
.venv/bin/python audio/clear.py 01-name             # voice against music, word by word, free
node render.js brand/hero.js still hero.png 2       # the brand sheets: hero, cast, colours, pov
node render.js brand/hero3d.js still hero3d.png 1   # the 3D hero and cast
```

## What is where
| Folder | Contents |
|---|---|
| `reels/<number-name>/` | `script.md` (script, scores, sources), `lines.json` (spoken lines), `voices/`, `scene.js`, `music.py`, `cover.js`, `caption.md` (caption and pinned comment). A 3D reel has `scene3d.js` and `cover3d.js` |
| `shared/` | The cast, and which voice each character has |
| `engine/` | Animation engine, clothes and hair, sets, props, brand pieces |
| `audio/` | Recording, trimming, music blocks, effects, mixing, voice clarity check |
| `engine3d/web/` | The 3D engine of the ग्राहक ग़ायब series, made with Three.js: people, props, shop, sculpted shapes |
| `engine3d/*.py` | Older 3D samples in Blender |
| `brand/` | Hero, cast, colour and चश्मा (POV) sheets |

Finished videos go to `finished/` and are not stored in the repository.
