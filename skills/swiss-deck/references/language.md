# The language, and how to compose with it

## Why it works
Swiss design lets the content's structure be the decoration. A reader sees the order of importance from size and position before reading a word. So each choice answers "what does this relationship look like?", not "how do I fill this box?".

## Compose from the message
Pick what dominates first. One thing per slide or section should be at least three times the size of its neighbours. Then place the rest around it.

| The content says | Ways to show it (choose, mix, or invent) |
|---|---|
| One fact matters | The number at 400–600px with one sentence. No box. |
| This changed | Two bars; or old value small and grey beside the new one large; or a line that breaks |
| A versus B | Two unequal halves in different tones; mirrored bars; one column crossing a shared axis |
| Parts of a whole | A strip cut in proportion; a ring; cells sized by importance |
| A sequence | Horizontal line, vertical line, descending staircase of cells, numbered rows |
| Ranked or parallel items | Rows with rules; unequal cells; a table. Equal cards only when the items are truly equal |
| Cause and effect | Flow with the turning point in accent; big cause on the left, effects stacked right |
| Evidence | The photo or screenshot running to the edge, with a narrow column of text |
| An argument | A sentence set as a headline across 10 columns, with notes beneath |
| Lots of exact values | A table with generous rows. Don't turn it into cards |

## Divide the grid
Uneven divisions have direction; even ones are static. Useful starts: 4+8, 5+7, 3+9, 7 then a gap then 4, 3+3+6, 8 over 4+4+4. Leave columns empty on purpose: `.c4` + `.at6.c7` gives text room to breathe. Let one cell span two rows. Align things across a gap, so that the eye finds the column without a line.

The headline does not have to be on top at full width. It can sit in a side column, share a row with a number, go at the bottom, or be the whole slide.

## Vary across the piece
- **Scale:** follow a dense slide with one that has a single statement.
- **Tone:** most paper, then ink or accent for the moments that matter. Roughly one full accent surface in six; never two in a row.
- **Container:** alternate boxed blocks, rule-only `.open` blocks, and nothing.
- **Structure:** avoid the same column division on neighbouring slides unless they form a deliberate series (three case studies), where sameness helps comparison.

Signs that you have fallen back on a template: every slide has label, headline, rule and a row of cards; every block is the same size; the accent appears in the same spot each time.

## Color roles
| Token | Default | Role |
|---|---|---|
| `--bg` `--fg` `--mut` `--hair` `--face` | paper, ink, grey, hairline, card | change with the tone, so use these rather than fixed colors |
| `--acc` | accent | text and thin marks |
| `--hot` | accent | filled areas, such as the one bar that matters |
| `--base` | warm grey | past, forecast, comparison |
| `--second` | blue | only when data has two real categories |

Within a view, use the accent for one idea. On an accent surface it becomes white automatically.

## Type
Deck sizes: display 172, h1 64, h2 38, h3 26, lead 27, text 21, small 18, label 15, num 76, num.xl 230. They are starting points. Set a number or a statement at any larger size with an inline `font-size`, with tracking −.045 to −.07em and line-height about .8. Don't go smaller than `.small` to make text fit: cut words or split the slide. Commas and descenders hang below the line at huge sizes, so leave about 15% of the size beneath.

Vietnamese capitals carry marks above and below, so don't tighten their leading. Japanese has no capitals: weight and size do the work. `.l2` sets a second language under a line. Use it only for bilingual pieces.

Labels are small, so a piece doesn't need one everywhere. Add one when it tells the reader something the headline doesn't.

## Charts
Draw them as inline SVG in the same language: flat fills, ink baseline at zero, direct labels rather than legends, faint gridlines only if values must be read off. Scale marks from the numbers, and place dates by real distance. Comparison data in `--base`, the point of the chart in `--hot`. A chart can be the whole slide.

## Images
Full-bleed or exactly on the columns, square corners. A caption goes beneath or in the next column, or on a solid block, not directly on the photo.
