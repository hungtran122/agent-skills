# Parts

Small pieces to combine. None of them fixes a layout. Any part works in a deck or a page, in any tone, at any column width.

## Frames
```html
<!-- deck --> <section class="slide" data-sec="footer label">…</section>
<section class="slide tone-accent" data-chrome="none">…</section>   <!-- no footer: covers, statements -->
<!-- page --> <section class="sec">…</section>   <!-- .tight less padding · .joined no top padding -->
```
- A slide is a column: its children stack with a 40px gap (`style="--sgap:24px"` changes it). Give `.fill` to the child that should take the remaining height, usually the grid.
- Canvas 1920×1080, 96px side margins. Usable height is about 880px with the footer.
- Tones for a slide, section or block: `tone-paper` `tone-card` `tone-ink` `tone-accent`. Everything inside recolors itself.
- Deck, run to the edge: `.bleed-l` `.bleed-r` `.bleed-t`, and `.bleed-b` with `data-chrome="none"`. Page: `.bleed` for full width.
- `{{BRAND}}` inserts the logo or wordmark. The deck footer already has it.
- Page navigation, outside any section: `<div class="topbar">{{BRAND}}<nav><a href="#a">…</a></nav></div>`.

## Arrange
- `.grid` is 12 columns. `.c1`–`.c12` width, `.at2`–`.at10` start column, `.r2` `.r3` row span. For row heights add `style="grid-template-rows:1.4fr 1fr"`.
- `.stack` is a vertical group, with the gap in `--s`. `.push` on a child sinks it to the bottom. `.line` is a horizontal group.
- `.mid` and `.end` align one cell vertically.
- On a page, `.c2`–`.c4` become halves on tablets and everything becomes one column on phones. Add `.half` to keep two per row on phones.

## Type
`.display` `.h1` `.h2` (heavy capitals) · `.h3` · `.lead` `.text` `.small` (grey; `<b>` inside turns ink) · `.label` · `.num` `.num.xl` · `.hl` accent · `.mut` grey · `.outline` outlined figures · `.l2` second language · `.measure` limits line length. `.head` groups label, headline and rule with the right spacing and can sit in any grid cell. Use real `h1`/`h2` tags for headlines.

## Structure
```html
<hr class="rule"> <hr class="hair"> <hr class="slab">
<div class="block">…</div>   <!-- .open rule only · .maybe dashed, undecided · .mark accent rule · .tone-ink / .tone-accent filled -->
<span class="chip">…</span> <span class="stamp">Passed</span> <span class="key">1</span>
<ul class="dash text"><li>…</li></ul>
```

## Data
```html
<!-- rows: index, schedule, ranking, scoreboard. --cols is any column template, --row the padding -->
<div class="rows" style="--cols:120px 1fr auto;--row:28px">
  <div class="row"><b class="h3 hl">01</b><span class="h3">Name</span><b class="num">42</b></div>
</div>

<!-- bars: --w is value ÷ largest. i: plain = ink, .was = comparison, .hot = the point. --h = thickness -->
<div class="bars" style="--h:54px">
  <div class="bar"><span>Forecast</span><div class="track"><i class="was" style="--w:100%"></i></div><b>2,780</b></div>
  <div class="bar"><span>Actual</span><div class="track"><i class="hot" style="--w:68.5%"></i></div><b>1,903</b></div>
</div>

<div class="tbl-scroll"><table class="tbl"><thead><tr><th>Item</th><th class="n">Value</th></tr></thead><tbody>…</tbody></table></div>

<!-- counts up, formatted for --lang. Add data-plain for years -->
<b class="num"><span class="count" data-from="66" data-to="94.5">94.5</span>%</b>

<!-- ring: --p is the share -->
<svg viewBox="0 0 140 140" width="240" role="img" aria-label="75%"><circle cx="70" cy="70" r="56" fill="none" stroke="var(--well)" stroke-width="18"/>
<circle class="arc" style="--p:.75" cx="70" cy="70" r="56" stroke="var(--hot)" stroke-width="18" transform="rotate(-90 70 70)"/></svg>

<!-- any other chart: your own svg. class="wire" makes a path draw itself -->
<path class="wire" d="M0 200 L300 120 L600 40" stroke="var(--fg)" stroke-width="4"/>
```

## Sequence
```html
<div class="flow"><div class="block">…</div><div class="block tone-accent">…</div></div>   <!-- any number, arrows drawn; .down = vertical -->
<div class="time"><div>…</div><div class="hot">…</div></div>                               <!-- any number of stops; .down = vertical -->
```
`.flow` steps can have different widths: `style="flex:2"`.

## Figure
```html
<figure class="fig"><img src="images/a.jpg" alt="What it shows"><figcaption class="small">…</figcaption></figure>
```
`.fit` shows the whole image on white (screenshots). A `<span class="label">` before the image becomes a black tab. In a deck, the figure fills its cell's height. Image paths are relative to `content.html`.

## Motion
Add `data-in` to what should enter: no value rises, or `left` `right` `pop` `fade` `grow` (rules). Order and delay follow the document; `data-d="0.8"` sets a delay in seconds. Bars, rings, wires and counters run by themselves. Leave headlines without it, so that a slide is never blank.

## Three sketches, to show the range
```html
<!-- a statement: one number is the slide -->
<section class="slide tone-ink" data-chrome="none">
  <p class="h2">Parcels lost last year</p>
  <div class="fill stack" style="justify-content:flex-end"><div class="num" style="font-size:640px;line-height:.8;letter-spacing:-.06em">3</div></div>
</section>

<!-- headline in a side column, evidence to the edge -->
<section class="slide" data-chrome="none"><div class="fill grid">
  <div class="c4 stack"><h2 class="h1">Built on the <span class="hl">night shift</span></h2><p class="lead push">Eleven nights, no closed days.</p></div>
  <figure class="fig c7 at6 bleed-r bleed-t bleed-b"><img src="images/line.jpg" alt="Sorting line"></figure>
</div></section>

<!-- cells sized by importance -->
<section class="slide"><div class="fill grid" style="grid-template-rows:auto 1fr 1fr">
  <h2 class="h1 c12">Faster, <span class="hl">with the same crew</span></h2>
  <div class="c6 r2 block tone-accent stack"><span class="label">Wait</span><b class="num xl push">12 min</b></div>
  <div class="c6 block stack"><span class="label">Solved at first contact</span><b class="num push">75%</b></div>
  <div class="c3 block open stack"><b class="num push">6</b><p class="text">people, unchanged</p></div>
  <div class="c3 block open stack"><b class="num push">2</b><p class="text">new channels</p></div>
</div></section>
```
