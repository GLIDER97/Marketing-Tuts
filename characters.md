# The cast: characters we can use again

The owner's rule (26 December 2026): every reel gets a fresh and unique story with its own characters. A new character is drawn only when a script needs it, never in advance. Then it is saved here.

| Character | Looks like | Can do | File | Used in |
|---|---|---|---|---|
| काका, the photographer | about 60, grey moustache, square glasses on the hair, green half sweater | happy, sad, asleep, talks, takes a photo, seen from behind | `look-test/man.js` | reels 1 and 2 (main person) |
| The student | young, ponytail, denim jacket, coral top, yellow bag strap | talks, thinks, stands in a door, seen from behind, points, holds things | `parts/girl.js` | reels 1 and 2 (helper) |
| The cheap customer | violet blazer, yellow shirt, shiny hair, always the same big smile | talks, winks, looks away, worried, as a blue light ghost, also as a photo print in 8 colours | `parts/customer.js` | reel 2, reel 3 (small part), reel 4 (the loan caller, with headset, shirt and tie), reel 5 (the fake client, who tells the story, also as a flat cut-out photo and made of cardboard: `cutMan` in `parts/edit.js`) |
| रिया, the bridal makeup artist | high bun with two makeup brushes in it, gold hoop earrings, nose pin, mustard top, dark apron with a brush pocket | talks, smiles, sad, scared (`wide`), one eyebrow up (`up`), crossed arms (`arms`), winks, seen from behind, hands (`riya` in `parts/girl.js`) | `parts/riya.js` | reel 3 (main person), reel 5 (small part, the first real client) |
| बबलू, the AC repair person | maroon monkey cap with a yellow pompom, yellow muffler, blue work jacket with an AC badge, stubble, red nose | talks, smiles, sad, scared (`wide`), one eyebrow up (`up`), phone at the ear (`call`), phone rings in the pocket (`lit`), winks, seen from behind, rides the scooter (`rider()` in `parts/bits.js`), hands (`bablu`) | `parts/bablu.js` | reel 4 (main person) |
| नैना, the video editor | about 22, short black bob with one teal strand, big orange hoodie, teal headphones around the neck | talks, smiles, sad, scared (`wide`), one eyebrow up (`up`), hands in front of the face (`hide`), hands together (`beg`), one finger up (`finger`), winks, hands (`naina`) | `parts/naina.js` (`nainaClose`) | reel 5 (main person) |
| Papa of नैना | big black moustache, grey hair at the sides, teal sweater vest with yellow diamonds, striped shirt | talks, smiles, proud, mouth full of sweets (`full`), mouth falls open (`jaw`), one eyebrow up, winks, hands (`papa`) | `parts/naina.js` (`papaClose`) | reel 5 (helper) |
| ईशान, the interior designer | hair in a small bun, neat beard, white linen shirt with paint spots, a fan of colour cards in the pocket | talks, smiles, sad, scared, waves, hand on the chest, phone at the ear | `parts/ishaan.js` | reel 6 (main person) |
| Two blue ticks | two small blue ticks with eyes, thin legs and a torch: one serious with a tie, one cheeky with red shoes | walk, run, talk, shine a torch | `parts/ishaan.js` (`tickMan`) | reel 6 (tell the story) |
| गुड्डू, the barber | huge perfect wave of hair, comb behind the ear, thin moustache, red apron with white stripes | talks, smiles, sad, whole body walks (`full`) | `parts/barber.js` | reel 7 (main person) |
| The voice of the map | a blue map arrow with a small calm mouth, never excited | talks, looks, blinks | `parts/barber.js` (`navi`) | reel 7 (tells the story) |
| The wet customer, the seller of map signs, the buffalo | office shirt and wet trousers; purple shirt and gold chain; a buffalo that chews | small parts | `parts/barber.js` (`WET`, `AGENT`, `buffalo`) | reel 7 |
| The suitcase | old brown suitcase, two metal locks as eyes, the lid is the mouth, stickers | talks, jumps, sleeps, falls over, bites, sunglasses (`cool`), price tag | `parts/travel.js` (`suitcase`) | reel 8 (tells the story) |
| कबीर, the travel agent | round friendly face, yellow shirt, sleep mask with two aeroplanes on the forehead | talks, sleeps, runs, phone at the ear, waves | `parts/travel.js` (`KABIR`) | reel 8 (main person) |
| The Goa group | fifteen people with sunglasses and hats | stand, wave, turn around, count | `parts/travel.js` (`guest`, `crowd`) | reel 8 (small part) |
| फ़रीदा, the carpenter | short black hair, safety glasses on the head (they can fall on the eyes: `goggles` 0-1), pencil at the ear, green dungarees with sawdust, small earrings | talks, smiles, shocked, winks, all arms of `person()`, hands (`farida`) | `parts/wood.js` (`FARIDA`) | reel 9 (main person) |
| The quotation | a paper with a face: clean, or dirty with oil stains as eyes and a chutney tear | talks, laughs, runs (`run`), arms, any lines on it (`qline`) | `parts/wood.js` (`quote`) | reel 9 (tells the story) |
| समोसे वाला | about 55, grey hair and moustache, vest, orange towel on the shoulder | talks, shrugs, throws a hot samosa, hands (`seller`) | `parts/wood.js` (`SELLER`) | reel 9 (helper) |
| Two customers and another carpenter | young woman with a violet sari; grandmother with a teal and yellow sari and glasses; man with a beard and a grey-blue shirt | small parts, hands (`lady`, `aunty`, `rival`) | `parts/wood.js` (`LADY`, `AUNTY`, `RIVAL`) | reel 9 |
| The elephant | grey-violet, sits, pink ears | sits, blinks, dances | `parts/wood.js` (`elephant`) | reel 9 (one joke) |
| A family from behind | three dark people in front of a bright TV, they clap | only from behind | `parts/naina.js` (`backHead`, `clap`) | reel 5 (first shot) |
| Hotel guests | summer: straw hat, green shirt with flowers; winter: round glasses, violet coat, red scarf | only for a moment, no voice | `parts/bablu.js` (`guestClose`) | reel 4 (small part) |
| Bride and groom | red lehenga, cream sherwani, red turban | stand, smile, dark in a door | `parts/customer.js` | reel 2, reel 3 (only on photos) |

## Businesses used
Every reel is told from the side of a different service or freelance business. Used: photo studio (reels 1 and 2), bridal makeup (reel 3), AC repair (reel 4), freelance video editing (reel 5), interior design (reel 6), barber shop (reel 7), travel agency (reel 8), carpenter (reel 9).

Voices: काका `bill`, student `jessica`, cheap customer `chris`, रिया `sarah`, बबलू `liam`, नैना `laura`, Papa `george`, storyteller `brian` (in reel 5 the cheap customer tells the story), ticks `daniel` and `charlie`, ईशान `will`, his customer `matilda`, map `alice`, गुड्डू `eric`, seller of map signs `callum`, suitcase `roger`, Goa customer `lily`, कबीर `harry`, quotation `adam`, grandmother `river`, समोसे वाला `bill` (the voice of काका; फ़रीदा does not speak). `bella` is still free. `aria`, `rachel`, `antoni`, `domi`, `arnold`, `josh`, `sam`, `fin`, `grace`, `dorothy`, `charlotte` do not exist there.

## For every new script
1. Main person: someone new, from a business that is not in the list above, with their own work, place, look, voice and problem. काका and the student had two reels, so they rest unless the owner asks for them. रिया, बबलू, नैना, ईशान, गुड्डू, कबीर and फ़रीदा had their reel too.
2. A saved character may play a small part, if it fits the story.
3. Name the characters under the script (new or saved), so the owner says yes to them together with the script. Draw only after that yes.
4. After the reel, add the new character to this list (look, what it can do, file, voice, reel) and the business to "Businesses used".
