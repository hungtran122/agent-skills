---
name: swiss-deck
description: Design HTML slide decks, reports, landing pages, dashboards and one-pagers in a Swiss International visual language - near-white paper, black grotesque capitals, one accent color, 12-column grid, rules instead of shadows - with a layout composed freshly for each piece of content. Use whenever the user wants HTML slides, a presentation, review, newsletter or report as HTML, or says "Swiss style", "phong cách Swiss", "tạo slide html", "trang html báo cáo", "HTMLスライド", even if they don't name the skill. Not for .pptx files.
---

# Swiss visual language

This skill gives you a visual language, not a template. The type, color, rules and motion stay constant so every piece is recognisably from the same family. The layout is yours: work it out from what the content says, each time. Two decks made with this skill should look like siblings, not copies.

## Workflow

1. **Understand the content.** What is the one thing the reader should remember? What kind of relationship does each part show: a change, a sequence, a ranking, a contrast, a part of a whole, a single fact? Use only facts the user gave you or asked you to find.
2. **Choose the format.** `deck` for something presented screen by screen. `page` for something read by scrolling: report, newsletter, landing page, dashboard. If the user didn't say, infer it from how it will be used.
3. **Sketch the compositions before writing markup.** For each slide or section, write one line: the message, what dominates, and how the 12 columns divide. Read the lines together and check that they differ in structure, scale and tone. Read `references/language.md` for how to do this well.
4. **Write `content.html`** from the parts in `references/parts.md`. It contains `<section>` elements and, when a piece needs something the parts don't cover, one `<style>` that uses the tokens. Inventing a new arrangement or a one-off graphic is expected.
5. **Build** (script paths are relative to this skill's folder):
   ```bash
   python scripts/build.py content.html -o out.html --format deck --title "Q3 review" --brand "Acme" --lang en
   ```
   Options: `--logo file.png`, `--accent "#0B5FB0"`, `--paper "#FFFFFF"`, `--footer "text"`, `--no-guides`, `--link-images`. Set `--lang` to the main language: it changes headline size and leading for Vietnamese and Japanese, and number format in counters.
6. **Check:** `python scripts/check.py out.html --out shots/`. Fix every FAULT, consider every HINT, then look at all the screenshots side by side. Ask: is it clear what to look at first on each one? Do neighbours differ? Is anything there only to fill space? If Playwright isn't available, tell the user that the result was not checked visually.

## What stays constant

- **One typeface**, Archivo. Hierarchy comes from size and weight, with big jumps between levels. Headlines are heavy capitals.
- **One accent color**, used for what matters most. Everything else is paper, ink and warm greys.
- **The 12-column grid**, left-aligned text, real margins.
- **Rules and flat areas** make structure. No rounded corners, shadows, gradients, decorative icons or emoji.
- **Few words.** Headlines state the finding, not the topic.
- **Quiet motion**: things enter once, in reading order. Nothing loops.

## What you decide each time

How the columns divide; where the headline sits, or whether a giant number replaces it; which slides are paper, ink or accent; boxes, bare rules or nothing around content; density; whether a chart, table, photo or sentence carries the message; the accent color if the user has a brand.

## Deliver

Give the user the built HTML, not `content.html`. For a deck: arrow keys move. For both: E edits text in the browser, Ctrl+S while editing downloads the edited copy, and Print → Save as PDF works. Fonts load from Google Fonts, so offline machines show a fallback. Name any image that is still a plate.
