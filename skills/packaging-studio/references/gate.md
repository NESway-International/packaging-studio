# Rate and improve gate

## 1. Automatic checks
`python3 scripts/kit.py check <project>/label [--version v1]` reports text or pictures leaving the print area, overlapping or squeezed text, contrast over the real artwork, and measured sizes. With `--version` it checks that saved version; without it, the current files. Fix every FAIL and consider every `look`. Size against the leaders is yours to judge. It cannot judge beauty, spelling, likeness to competitors or missing content.

## 2. Look, pass or fail
Open every pack at full size, then the `sheet.png` (normal, small, grey, blurred). If an item cannot apply yet, such as leaders for a demo, write "not judged" and why. Do not count it as a pass.
- [ ] Reads as its category beside the leaders
- [ ] No competitor's signature device or layout
- [ ] Brand and variant readable at 200 px high
- [ ] Sizes match or beat the measured leaders, or the profile explains why not
- [ ] One main effect, one supporting picture, some empty space
- [ ] Different layouts across concepts; own colours and effect per product
- [ ] Special effect on one product only
- [ ] A small detail links brand and product
- [ ] No unpleasant accidental meaning
- [ ] No picture covers a word; nothing cut in a bad place
- [ ] Spelling right in every language; second language marked for a native reader
- [ ] No forbidden words or unsupported claims

## 3. Score, 10 points each
Layout · Colour · Logo · Product name · Main effect · Supporting picture · Background · Small text

Write a reason for every part under 9. If a part does not apply, leave it out and scale the total to 80.

## 4. Improve, at least once
- One line per weak part: what is wrong, what will change.
- For our own concepts, fix the two lowest parts and all parts under 8, as version `v2`. For someone's existing design, fix only what they asked, list the rest, and repeat sections 1 and 2; scoring is optional there. For our own, repeat sections 1–3.
- `python3 scripts/kit.py compare <project>/label v1 v2` shows both together. If v2 is not clearly better, try again. Never raise a score without a visible change.

**Client-ready:**
- [ ] Sections 1 and 2 pass
- [ ] Reaches the profile's score (default 68 of 80, no part under 7; a working guide, not a proven limit)
- [ ] As finished as the leaders' packs
- [ ] No rough cut-outs, blur, stretching, false light, odd shadows, uneven gaps or AI errors
- [ ] The label looks printed on the pack
- [ ] On a real pack image. A drawn stand-in is a layout study only

After three loops without success, drop the concept and say so.
