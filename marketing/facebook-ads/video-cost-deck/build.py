#!/usr/bin/env python3
"""Build public/index.html from source/ (deck.json order + deck.css + slides/*.html). Run: python3 build.py"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
deck = json.load(open(f"{H}/source/deck.json"))
css = open(f"{H}/source/deck.css").read()
slides = []
for sid in deck["order"]:
    s = open(f"{H}/source/slides/{sid}.html").read()
    slides.append(re.sub(r"<aside>.*?</aside>", "", s, flags=re.S).strip())  # notes stay in source only
font = next(iter(deck["faces"].values()))["href"]
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{deck['title']}</title>
<link rel="stylesheet" href="{font}">
<style>{css}
html,body{{margin:0;height:100%;background:#0d141b;overflow:hidden}}
#stage{{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:center}}
#stage>section{{position:absolute;inset:0;width:1920px;height:1080px;display:none}}
#stage>section.cur{{display:flex}}
#nav{{position:fixed;bottom:14px;right:18px;font:14px Inter,sans-serif;color:#c9c4b8;display:flex;gap:10px;align-items:center}}
#nav button{{background:#22303d;color:#f3f1ec;border:0;border-radius:6px;padding:6px 12px;font:inherit;cursor:pointer}}
</style></head><body><div id="stage">
{chr(10).join(slides)}
</div>
<div id="nav"><button id="prev" aria-label="Previous slide">◀</button><span id="pos"></span><button id="next" aria-label="Next slide">▶</button></div>
<script>
const S=[...document.querySelectorAll('#stage>section')];let i=Math.max(0,Math.min(S.length-1,(parseInt(location.hash.slice(1))||1)-1));
function show(n){{i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,k)=>s.classList.toggle('cur',k===i));document.getElementById('pos').textContent=(i+1)+' / '+S.length;history.replaceState(null,'','#'+(i+1));}}
function fit(){{const k=Math.min(innerWidth/1920,innerHeight/1080);document.getElementById('stage').style.transform=`translate(-50%,-50%) scale(${{k}})`;}}
addEventListener('resize',fit);addEventListener('keydown',e=>{{if(['ArrowRight','PageDown',' '].includes(e.key))show(i+1);if(['ArrowLeft','PageUp'].includes(e.key))show(i-1);}});
document.getElementById('next').onclick=()=>show(i+1);document.getElementById('prev').onclick=()=>show(i-1);
let x0=null;addEventListener('touchstart',e=>x0=e.touches[0].clientX);addEventListener('touchend',e=>{{if(x0==null)return;const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>40)show(i+(d<0?1:-1));x0=null;}});
fit();show(i);
</script></body></html>"""
open(f"{H}/public/index.html", "w").write(page)
print("built", len(slides), "slides")
