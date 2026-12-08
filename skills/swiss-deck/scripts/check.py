#!/usr/bin/env python3
"""Screenshot the result and report faults.   python check.py out.html --out shots/

Deck: every slide at 1920x1080. Page: full length at 1440 and 390 px wide.
FAULT = broken (text spills, overlaps, runs under the footer, sideways scroll). Exit code 1.
HINT  = worth a look (same composition twice running, mostly empty slide, tiny type).
Needs: pip install playwright && playwright install chromium
"""
import argparse, sys
from pathlib import Path

JS = r"""
deckMode=>{
 const faults=[],hints=[],part=deckMode?document.querySelector('.slide.live'):document.getElementById('root');
 const o=part.getBoundingClientRect(),W=o.width,H=o.height;
 const R=e=>{const r=e.getBoundingClientRect();return{l:r.left-o.left,t:r.top-o.top,r:r.right-o.left,b:r.bottom-o.top}};
 const nm=e=>'.'+(e.getAttribute('class')||e.tagName).trim().split(/\s+/).join('.')+' "'+e.textContent.trim().replace(/\s+/g,' ').slice(0,34)+'"';
 const foot=deckMode&&part.querySelector('.foot'),lim=foot?R(foot).t:H;
 const tr=(p)=>{const g=document.createRange();g.selectNodeContents(p);const b=g.getBoundingClientRect();return{l:b.left-o.left,t:b.top-o.top,r:b.right-o.left,b:b.bottom-o.top}};
 const w=document.createTreeWalker(part,NodeFilter.SHOW_TEXT),seen=new Set(),texts=[];let n;
 while(n=w.nextNode()){const p=n.parentElement;if(!n.data.trim()||seen.has(p)||p.closest('.guides,.foot,svg,style,script'))continue;seen.add(p);
  const r=tr(p),cs=getComputedStyle(p);
  if(!/[,;gjpqy()\[\]|\u0323\u0327]/.test(p.textContent.normalize('NFD')))r.b-=.2*parseFloat(cs.fontSize);   /* no descenders: the box is taller than the ink */
 if(r.r-r.l<1)continue;texts.push([p,r]);
  if(!p.closest('.tbl-scroll,nav')&&(r.r>W+1||r.l<-1||(deckMode&&(r.b>H+1||r.t<-1))))faults.push('outside the canvas: '+nm(p));
  if(foot&&r.b>lim+1)faults.push('under the footer: '+nm(p)+' by '+Math.round(r.b-lim)+'px');
  for(let a=p;a&&a!==part;a=a.parentElement){if(a.matches('.block,.chip,.stamp,.key,[class*=tone-]')){const q=R(a);if(r.b>q.b+2||r.r>q.r+2)faults.push('spills out of its block: '+nm(p));break;}}
  if(parseFloat(cs.fontSize)<(deckMode?14:12))hints.push('tiny type '+cs.fontSize+': '+nm(p));}
 if(foot)part.querySelectorAll('svg,img,.ph,.block,.track').forEach(e=>{if(!e.closest('.foot,.block .block')&&R(e).b>lim+1)faults.push('under the footer: '+(e.tagName==='svg'?'chart '+(e.getAttribute('aria-label')||''):nm(e))+' by '+Math.round(R(e).b-lim)+'px');});
 /* text over text */
 for(let i=0;i<texts.length;i++)for(let j=i+1;j<texts.length;j++){const[a,x]=texts[i],[b,y]=texts[j];
  if(a.contains(b)||b.contains(a)||a.closest('.outline')||b.closest('.outline'))continue;
  const fa=parseFloat(getComputedStyle(a).fontSize),fb=parseFloat(getComputedStyle(b).fontSize);
  /* compare ink, not line boxes: trim the empty band above capitals and below the baseline */
  const px=Math.min(x.r,y.r)-Math.max(x.l,y.l),py=Math.min(x.b-.14*fa,y.b-.14*fb)-Math.max(x.t+.18*fa,y.t+.18*fb),fs=Math.min(parseFloat(getComputedStyle(a).fontSize),parseFloat(getComputedStyle(b).fontSize));
  if(px>4&&py>fs*.45)faults.push('text over text: '+nm(a)+' / '+nm(b));}
 /* blocks over blocks, siblings in a grid/stack/flow */
 part.querySelectorAll('.grid,.stack,.flow').forEach(g=>{const k=[...g.children].filter(e=>getComputedStyle(e).position!=='absolute');
  for(let i=0;i<k.length;i++)for(let j=i+1;j<k.length;j++){const a=R(k[i]),b=R(k[j]);if(Math.min(a.r,b.r)-Math.max(a.l,b.l)>2&&Math.min(a.b,b.b)-Math.max(a.t,b.t)>2)faults.push('blocks overlap: '+nm(k[i])+' / '+nm(k[j]));}});
 /* chart labels: inside the svg, and not half in / half out of a bar */
 part.querySelectorAll('svg').forEach(v=>{const V=R(v),bars=[...v.querySelectorAll('rect')].map(R);
  v.querySelectorAll('text').forEach(t=>{const r=R(t),m=(r.t+r.b)/2,q='"'+t.textContent+'"';
   if(r.l<V.l-2||r.r>V.r+2||r.t<V.t-2-.2*(r.b-r.t)||r.b>V.b+2+.2*(r.b-r.t))faults.push('chart label cut off: '+q);
   bars.forEach(b=>{if(m>b.t&&m<b.b&&((r.l>=b.l&&r.l<b.r&&r.r>b.r+1)||(r.r<=b.r&&r.r>b.l&&r.l<b.l-1)))faults.push('chart label crosses the edge of a bar: '+q);});});});
 let sig='',low=0;
 if(deckMode){
  const cells=[...part.querySelectorAll(':scope>.grid>*,:scope>.flow>*,:scope>.stack>*,:scope>.rows>*')];
  sig=cells.map(e=>{const r=R(e);return[Math.round(r.l/80),Math.round((r.r-r.l)/80)].join('x')}).join(' ');
  part.querySelectorAll('.block,img,.ph,svg,.track').forEach(e=>{if(!e.closest('.foot'))low=Math.max(low,R(e).b)});texts.forEach(([p,r])=>{low=Math.max(low,r.b)});
  if(foot&&low<lim*.68)hints.push('content stops at '+Math.round(low/lim*100)+'% of the height; make the main thing larger or give the cells .fill');
 }else if(document.documentElement.scrollWidth>innerWidth+1)faults.push('page scrolls sideways: '+document.documentElement.scrollWidth+'px wide in a '+innerWidth+'px window');
 return{faults:[...new Set(faults)],hints:[...new Set(hints)].slice(0,6),sig};
}
"""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path)
    ap.add_argument("--out", type=Path, default=Path("shots"))
    ap.add_argument("--font-css", type=Path, help="serve this CSS instead of Google Fonts when offline")
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("playwright missing: pip install playwright && playwright install chromium")
    a.out.mkdir(parents=True, exist_ok=True)
    bad = 0

    def report(name, r, extra=()):
        nonlocal bad
        bad += len(r["faults"])
        print(name + ("" if r["faults"] or r["hints"] or extra else ": ok"))
        for x in r["faults"]: print("   FAULT", x)
        for x in [*r["hints"], *extra]: print("   HINT ", x)

    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        if a.font_css:
            css = a.font_css.read_text()
            pg.route("**/fonts.googleapis.com/**", lambda r: r.fulfill(body=css, content_type="text/css"))
        pg.goto(a.file.resolve().as_uri(), wait_until="load")
        pg.mouse.move(960, 540)
        pg.evaluate("document.fonts.ready")
        if not pg.evaluate("[...document.fonts].some(f=>f.family.includes('Archivo')&&f.status==='loaded')"):
            print("WARNING: Archivo did not load; measured with a fallback font")
        if pg.evaluate("CFG.format") == "deck":
            prev = None
            for i in range(pg.evaluate("deck.s.length")):
                pg.evaluate(f"deck.show({i})"); pg.wait_for_timeout(2400)
                pg.screenshot(path=str(a.out / f"slide-{i+1:02d}.png"))
                r = pg.evaluate(JS, True)
                report(f"slide {i+1:02d}", r, ["same composition as the previous slide"] if r["sig"] and r["sig"] == prev else [])
                prev = r["sig"]
        else:
            for w in (1440, 390):
                pg.set_viewport_size({"width": w, "height": 900})
                pg.evaluate("document.querySelectorAll('section').forEach(s=>s.classList.add('live'))")
                pg.wait_for_timeout(2400)
                pg.screenshot(path=str(a.out / f"page-{w}.png"), full_page=True)
                report(f"page at {w}px", pg.evaluate(JS, False))
        for e in errs:
            bad += 1; print("JS ERROR", e)
        b.close()
    print(f"{bad} fault(s). Screenshots in {a.out}/")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
