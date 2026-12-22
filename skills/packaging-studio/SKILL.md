---
name: packaging-studio
description: Generic packaging and label concept studio for any brand, product or pack type (bottle, sachet, tube, jar, box, wrap, single product or full range), and a generator that moulds it into a brand-specific skill. Covers intake questions, measuring category leaders, concept lanes, free code-made labels with automatic checks, and a rate-and-improve gate before anything is shown. Use it whenever someone wants pack ideas, label designs, a product range look, a redesign or better versions of a pack for a brand that has no moulded skill of its own, or asks to create, set up or adapt a packaging skill for a new brand or client. If a brand-specific skill made by this one exists, use that; it loads this one.
---

# Packaging Studio

This skill holds the **method**. It knows no brand. A **profile** holds one owner's taste, fixed assets and forbidden words. Keep them apart: when one product's answer (a colour, a gem, a badge) leaks into the method, every later product starts to look the same.

Paths such as `scripts/` and `references/` are relative to this skill's folder. Projects and results go in the user's own folder, never in here.

## Choose the route

| The user wants | Do this |
|---|---|
| **New design or range** | The full process, steps 1–7 |
| **A plan only** | Steps 1–4, then stop. Critique and fix each idea once in writing. Give no scores out of 80, because there are no images to judge. Still name a recommendation, runner-up and weakest, and end with one decision question plus the open intake questions, eight in total |
| **One design improved** | "Improve one design" below. No scaffolding, brief or new concepts |
| **A skill for a brand** | "Mould a new skill" below. Read only that section, the intake rules in step 1, the profile template and, for regulated products, the end of `references/formats.md` |

## Load a profile
A brand-specific skill sent you here → use the profile it names. Otherwise, for a new design or plan, fill the project's `profile.md` (from `assets/profile-template.md`) with what is known. An improvement or a mould request needs no profile first.

If the profile and this file disagree, the profile wins, except on honest claims and copying competitors. **For an outside client, ignore the taste, brands and motifs in the surrounding project's files.** They belong to someone else.

Put each fact in one place: lasting brand facts in `profile.md`, this job's facts in `brief.md`, measurements in `research.md`. Point to them instead of repeating.

## The ten principles
1. **Category first, twist second.** Study the leaders before drawing. A pack that does not read as its category is ignored, however clever it is.
2. **Words big, order clear.** Usually brand → variant → type → claim → ingredient or feature → size. Let the profile or the leaders change this: luxury candles often lead with the scent.
3. **Contrast fits the profile and stays readable.** Mass-market usually needs high contrast; a quiet luxury brand may not, but its text must still be legible.
4. **Show the product truth:** what is inside, or how it works.
5. **One main effect.** One hero, one supporting picture, one text group, some empty space.
6. **Stay inside the print area.** Mark it first.
7. **One family, separate personalities.** Fix logo, order, type and grid. Vary colour pair, material and small graphics. A recolour is not a new product.
8. **A special effect belongs to one product.** Repeated everywhere, it stops being special.
9. **One small living detail** links brand and product. It is often what is missing when a good design "lacks something".
10. **Check accidental meanings.** A braid can look like loose hair; brown specks can look like dirt.

## The process

### 1. Intake
Start a folder with `python3 scripts/new_project.py <slug> "<Title>"`, which makes `packaging/<slug>/` with a brief, profile and research file. Use the user's own folder layout if they have one. Fill `brief.md`.

Ask missing questions once, together, **eight at most**, merging related ones. Skip what is already answered.
- **Needed:** packs they admire and why; what is fixed (shape, size, lid, colours, logo, spelling); the products with their exact names, and whether a person appears.
- **If the answer changes the design:** buyer and price; print area and budget; markets and languages; real ingredients and supported claims; what leads, brand or product; where it is sold; what must never appear; who approves and when.

Suggest an answer for **preferences** (style, layout, what leads). Never suggest **facts** (ingredients, markets, weights, proof): a guess there looks like an answer.

If someone can reply now, ask before step 3. If not, assume, mark it **[CONFIRM]**, state it in the reply and carry on. For an unknown size, assume a common one and say so. Stop only if you do not know what the product is.

**New brand name?** Search the exact name in quotes with the product word, then with neighbouring categories (a candle brand: perfume, home fragrance, gifts) and once with a shop or "buy". Report every match, even in a neighbouring category. Finding nothing proves nothing: say a trademark check is needed either way.

### 2. References
Study and **measure 2–3 category leaders**: printed height, brand width, name height, smallest text, word count, badge, signature device. These become targets.
- You need a straight front photo. Try in turn: an image search result, a retailer's product page (its main image address is often in the `og:image` tag), another retailer, then a page capture with `python3 scripts/ref_screens.py <folder> <url>…`. After about three failed shops per brand, use the best photo you have or another leader, and say so. Open every image before relying on it.
- `python3 scripts/kit.py measure <photo> --pack x0,y0,x1,y1 name=x0,y0,x1,y1 …` turns boxes into shares of the pack. Give millimetres only when a real dimension is known. If sources disagree, use the maker's own figure, or give shares only.
- Find the front text the market requires and its minimum size (net quantity, warnings). It can shape the layout.
- Then look at marketplaces, awards and `references/idea-bank.md`. If no leader can be found, say so and mark the targets as guesses.

### 3. Think
In `research/research.md`: codes to keep, competitor devices to avoid, white space, the product table (range only) and three options for the living detail. Concepts may each test a different one, or none; the chosen design ends with exactly one. Read `references/formats.md` for every pack part involved; a gift jar needs the jar, box and gift rows.

### 4. Concepts
Default for a new design: six concepts in three lanes, two each, **six different layouts**, same product in all.
- **A. Category plus:** closest to the leaders, with one device we own
- **B. Bold contrast:** easiest to tell apart. For a quiet brand, use contrast of material, space or one colour field, not loudness
- **C. Stretch:** a new idea that still belongs to the category

Write them in `concepts/directions.md`: idea, layout, what it takes from the product, living detail if any, what was fixed after critique, main risk. For a range, add how it changes from product to product. For a gift or multi-part pack, add lid, box and opening. A small redesign may need only two. For a range, prove the layout on the longest name, shortest name, lightest and darkest product before making them all.

### 5. Make
Art without text comes from an image tool; **words, colours and layout come from code**. Edits are then free and spelling stays exact. Read `references/making.md`, which covers `scripts/kit.py`. Check the budget first and keep about a third for improvements.

### 6. Rate, improve, then show
Never present a version 1. Follow `references/gate.md`: automatic checks, look at every image yourself, score, fix, score again. Drop what is not client-ready and show fewer. A drawn stand-in may be shown only as a layout study, and labelled so.

### 7. Show and record
Present one recommendation, a runner-up, the weakest and one clear question. Use the project's existing showcase if it has one. Log the round in `brief.md`. Note reactions **by part** (logo, layout, colour, effect, type): keep liked parts, change the rest. Put lasting taste in the profile, one-product choices in its history section.

## Improve one design
For a label in the kit (`references/making.md` has the details):
```bash
python3 scripts/kit.py build <label folder> --version v1     # the design as it is
# edit label.html or products.json
python3 scripts/kit.py build <label folder> --version v2
python3 scripts/kit.py compare <label folder> v1 v2
```
For a demo, first run `kit.py init <label folder> --demo box`. For a finished image with no source, rebuild the label in the kit or edit the image, and say which.

1. **See the problem.** Work on a copy. If the file does not show the fault described, say so and ask for the right file. You may rebuild the described fault to show the fix: keep the original as `original` and the rebuilt fault as `v1`.
2. Save `v1` and read its checks.
3. **Fix what was asked and leave the rest alone.** Mention other weak points; do not redesign them unasked.
4. Save `v2`, check, and compare with `v1`. Look at both. Measured facts are enough; give a score out of 80 only if the user wants one or the design is going to a client.
5. Reply with before and after, what changed, what did not, and what still stops it being client-ready.

## Mould a new skill
```bash
python3 scripts/mould.py <skill-name> --brand "<Brand>" [--for "<products or client>"] [--personal | --dest <folder>]
```
By default it goes in the current project's `.claude/skills/`; `--personal` puts it in `~/.claude/skills/` for every project. It needs packaging-studio installed too. A new skill may only show up in a new session. For any other `--dest`, tell the user it is not active until moved into one of those folders.
1. Fill `profile.md` from the user's words, files and earlier work. Leave unknowns as **[ASK]**, keep rows whose relevance you cannot judge yet, and split or add rows to fit the trade, such as one pack row per format. Your suggestions stay in the reply; they enter the profile only when accepted.
2. Add only what is different for this trade or client under "Only for <Brand>", such as food rules or two pack formats. `references/formats.md` has a section on regulated products.
3. Ask for the unknowns that matter most, using the intake rules: once, eight at most, suggestions for preferences only. The rest can wait for the first project. Skip the name search unless the brand is new to the market.
4. Check: is every unknown visible, is nothing guessed, and is no other client's detail inside?

Moulded skills load this one, so improving the method here improves them all.

## Limits to keep
- Never copy a competitor's layout, badge or signature device.
- No unproven claims, numbers, seals or medical promises. Regulated text needs a qualified person.
- Scores are your judgement, not customer data. Renders are concepts, not print files.
