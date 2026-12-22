# Making recipe

## 1. Blank pack
From the user's pack photo, with an image tool: "Exact same <pack> shape, completely blank, no label, no text, no logo. Neutral light-grey body, <cap colour>. Straight front view, centred, soft studio light, plain light background." Neutral grey takes any colour later.

No photo or no budget yet? Start on a drawn stand-in: `kit.py init … --demo sachet|pouch|wrap|box|bottle|tube|jar`. Good for layout, never for a client.

## 2. Text-free art
"<Ingredient or effect> as an isolated object, <material>, <light>, sharp edges, high contrast, on plain <black / white>. No text, no letters, no logo, no packaging."
- Show the real form, cut or open if that explains it. Say what it must not look like.
- Dark objects on dark labels need rim light. Glitter and splashes cut out badly, so make them on plain black or white.
- Make few pieces and reuse them. People drift to dominant; ornaments appear unasked, so say "no ornaments".

Any image tool the user has works, and so do their own photos, licensed stock, or shapes drawn in SVG. No image tool? Say so, and design with SVG and type; many strong packs use nothing else. Ask before spending paid credits.

## 3. Label kit (free to re-run)
Needs Python 3.9 or newer with Pillow and numpy, and Google Chrome, Chromium or Edge. If something is missing the script says what; ask before installing it. `CHROME=/path/to/browser` picks a browser.
```bash
K=<this skill>/scripts/kit.py
python3 $K init <project>/label --demo box            # or: --plate blank.png
python3 $K outline <project>/label                    # view outline.png: is the front marked right?
python3 $K build <project>/label [--version v1] [id…] # packs, labels, sheet.png, and the checks
python3 $K check <project>/label                      # checks the current files; add --version v1 for a saved version
python3 $K compare <project>/label v1 v2
```
| File | Holds |
|---|---|
| `pack.json` | plate, front polygon and pack box in plate pixels, optional `mask` (white = body to recolour) |
| `products.json` | words, colours and art per product. Optional `brandInk` and `nameInk` |
| `label.html` | the layout. Positions and sizes are in the `SET` block at the top of its script. **The starter is a plain example: redesign it.** One HTML file per concept: `--template concept-b.html` |

Each build also saves its layout, words and pack settings in `out/<version>/source/`, so old versions can be checked and rebuilt. Pictures and fonts are not copied, so give changed art a new file name. A finished version is not overwritten by changed files unless you add `--replace`.

Rules the checks depend on:
- Put background and effects in an element with class `art`; it is clipped to the front.
- Put `data-role="brand"`, `name`, `type`, `claim`, `size` and so on on every text element, and `data-pic` on the supporting picture. These are not clipped, so overflow is caught, not hidden.
- An SVG logo gets `data-role="brand" data-ink="#fff"`.
- `KIT.at(y)` gives the left and right edge of the front at height y; `fit(el, width)` sizes a line to a width.
- Fonts: add `@font-face` with a file beside the template. Check the licence.

The `examples/` folder in the project repository shows four finished ranges made only with SVG: tea pouch, sauce bottle, soap box and candle jar.

The kit handles straight front views. For angled packs or strong wraps, use it for the flat label and place it in another tool.

## 4. Exact words in AI renders
Only for a quick mood check. Accents flip, and Urdu or Arabic is unreliable. Proofread everything.
