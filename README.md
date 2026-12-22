# Packaging Studio

A Claude skill that designs packaging the way a careful studio does. It studies the leading packs first, plans clearly different ideas, builds the labels in code, and improves its own work before showing you anything.

It works for bottles, sachets, pouches, tubes, jars, boxes and wraps, for one product or a full range.

![Three tea pouches made by the kit](docs/fernway-tea.png)

The same method should not give every brand the same look. More examples:

**Old Hob hot sauce.** Loud. The flame gains a layer as the sauce gets hotter.

![Three hot sauce bottles](docs/old-hob-hot-sauce.png)

**Tidebar soap.** Fresh. The bar is cut open to show the layers of each recipe.

![Three soap boxes](docs/tidebar-soap.png)

**Lowlamp candles.** Quiet. One lamp sinks lower on the label as the evening gets later.

![Three candle jars](docs/lowlamp-candle.png)

*All four brands are made up. The labels are HTML and SVG on drawn packs, made without an image generator, so they are layout studies and not product photos. Sources are in [`examples/`](examples).*

## Install

In Claude Code:

```
/plugin marketplace add NESway-International/packaging-studio
/plugin install packaging-studio@packaging-studio
```

Or copy the folder `skills/packaging-studio` into `~/.claude/skills/` (all your projects) or a project's `.claude/skills/`. Then start a new session.

The label tool also needs Python 3.9 or newer, two Python packages, and Chrome, Chromium or Edge:

```
python3 -m pip install -r requirements.txt
```

If Python refuses because it is managed by your system, make a virtual environment first: `python3 -m venv .venv && source .venv/bin/activate`.

## Use

Just describe the job:

- "We're launching four soaps for gift shops. Plan the packaging directions before drawing anything."
- "Design a label for a 250 ml hot sauce bottle. Here is a photo of the bottle."
- "The name on this label is too small. Fix it and show me before and after."
- "Set up a packaging skill for my client Crunch Co, they make snack bars."

## What it does

1. **Asks** what is missing, once, with suggested answers for matters of taste.
2. **Measures** two or three leading packs, so sizes have a target.
3. **Plans** six ideas in three groups: close to the category, bold contrast, and a stretch.
4. **Builds** labels in code, so changing words and colours is free.
5. **Checks, scores and improves** each design before you see it.
6. **Records** what you liked, so the next round starts further ahead.

### A skill for each brand

One command makes a small skill with a brand's taste, fixed parts and forbidden words. The method stays in one place, so every brand skill improves with it.

```
python3 skills/packaging-studio/scripts/mould.py crunch-co-packs --brand "Crunch Co" --for "snack bars"
```

### The label kit on its own

```
cd skills/packaging-studio/scripts
python3 kit.py init my-label --demo jar     # or --plate photo-of-blank-pack.png
python3 kit.py build my-label               # then edit products.json and label.html
```

It places the label on the pack with the pack's own light, and reports text outside the print area, overlaps, weak contrast, missing files and measured sizes.

## Limits

- The kit handles packs photographed straight from the front. Angled packs need another tool.
- It makes concepts, not print files. Your printer's drawing and a print designer come next.
- The automatic checks cannot judge beauty, spelling or likeness to another brand.
- Scores are Claude's judgement, not customer research.
- Label law differs by country. A qualified person must approve claims and required text.
- Reference photos of other brands are for private study. Do not copy or publish them.

## Privacy

The scripts run on your computer and send nothing anywhere. `ref_screens.py` opens only the web addresses it is given.

## Test

```
python3 -m unittest discover tests
```

`evals/` holds three practice requests for testing the skill with Claude. Those runs use your plan or credits.

## Licence

[MIT](LICENSE)
