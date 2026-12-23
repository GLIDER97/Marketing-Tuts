# विपुल भैया reels

Hindi business-comedy reels for [@vipulsingh_ai](https://instagram.com/vipulsingh_ai). *हँसते-हँसते धंधा सीखो.*

## Make a reel
Open Claude Code on this repository and say, for example, **"make reel 5"**. Claude follows `CLAUDE.md` and sends the MP4, cover, caption and pinned comment.

## Reels
| No. | Name | Topic (one lesson) | Comedy format | Hook | Ending | Status |
|---|---|---|---|---|---|---|
| | *(none yet)* | | | | | |

`reels/00-voice-options` is not a reel. It is the clip for choosing the hero's voice.

## Starter ideas
1. **"सबके लिए है!"**: चिंटू sells a comb to a bald man. One customer, one problem, one line. "मैं ___ को ___ की परेशानी से ___ दिलाता हूँ". (The joke stays on चिंटू, not on the man.)
2. **दादी का टेस्ट**: "360 degree solutions" meets दादी. Say what you sell in one plain sentence.
3. **छूट की बीमारी**: discounts grow until the shopkeeper pays the customer. A strong offer without cutting the price.
4. **भूत ग्राहक**: "सोच के बताता हूँ" as a horror film. Three follow-up messages, word for word.
5. **लोगो में तीन महीने**: 47 shades of blue, zero customers. Customers first, polish later.
6. **पहले 10 ग्राहक**: a list of 50 known people and the exact message to send.
7. **ब्रांड का रिश्ता**: a rishta biodata that says only "लड़का अच्छा है". Be known for one thing.
8. **12 व्यू, 11 मम्मी के**: three kinds of content: problem, proof, process.
9. **गोलगप्पे वाले का GTM**: a go-to-market plan in five questions.
10. **Lead है या टाइमपास?**: a police interrogation. Three questions that sort buyers from browsers.
11. **जासूस अंकल**: read unhappy reviews in your market to find what customers are missing.
12. **Boost बटन का नशा**: test a small budget with one offer and one audience before spending more.

## Commands
```bash
./setup.sh                                          # once on a new machine
.venv/bin/python audio/lines.py 01-name --cost      # what the voices will cost
.venv/bin/python audio/lines.py 01-name             # record the missing lines
./preview.sh 01-name 1.5,7,15                       # quick stills -> work/preview.png
./make.sh 01-name                                   # finished/01-name.mp4 and the cover
./preview.sh 01-name                                # a still of every half second
.venv/bin/python audio/listen.py 01-name            # AI listening check, costs very little
node render.js brand/hero.js still hero.png 2       # the brand sheets: hero, cast, colours
```

## What is where
| Folder | Contents |
|---|---|
| `reels/<number-name>/` | `script.md` (script, scores, sources), `lines.json` (spoken lines), `voices/`, `scene.js`, `music.py`, `cover.js`, `caption.md` (caption and pinned comment) |
| `shared/` | The cast, and which voice each character has |
| `engine/` | Animation engine, clothes and hair, sets, props, brand pieces |
| `audio/` | Recording, trimming, music blocks, effects, mixing, listening check |
| `brand/` | Hero, cast and colour sheets |

Finished videos go to `finished/` and are not stored in the repository.
