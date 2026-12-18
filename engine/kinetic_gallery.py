"""Offline, theme-aware review sheet for all registered kinetic effects."""

import argparse
import json
from pathlib import Path
from html import escape

if __package__:
    from .kinetic_type import kinetic, EFFECTS, DEPTH
else:
    from kinetic_type import kinetic, EFFECTS, DEPTH

PAGE = """<!doctype html><!-- Muse WeChat 1.1.0 | Copyright 2026 Apang | AGPL-3.0-or-later | No warranty | Source, license and notices in muse-wechat-skill-1.1.0.zip -->
<html lang="zh-CN"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>阿胖 AI 手记 · 文字动效</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f2ed;font:14px -apple-system,"PingFang SC",sans-serif;color:#302820}
main,nav{max-width:1060px;margin:auto;padding:0 20px}header{background:#fffefa;position:sticky;top:0;z-index:2;border-bottom:1px solid #ddd7cb}
nav,nav div,section,small,footer{display:flex;align-items:center;justify-content:space-between;gap:10px}
nav{padding:13px 20px}b{font:800 19px "Songti SC",serif}b em{color:var(--accent);font:italic bold 22px Georgia;margin-right:8px}
button,select{cursor:pointer;border:0;background:#eeeae2;color:#312b25;padding:9px 13px;border-radius:7px;font:inherit}
#restart{background:var(--accent);color:white}section{margin:20px 0 14px;color:#645e56}
article.compare{grid-template-columns:repeat(2,minmax(0,1fr));max-width:760px;margin:auto} .badge{font:bold 11px Georgia;color:var(--accent);margin-left:4px} article{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:38px}
.tile{background:white;border:1px solid #e5e1d8;border-radius:12px;padding:14px 15px;min-width:0}
.tile:hover{border-color:var(--accent)}
small{font-size:13px;color:#625d55}i{font:bold italic 16px Georgia;color:var(--accent)}
.art{height:86px;display:flex;justify-content:center;align-items:center}
.art>span{display:flex!important;max-width:100%}svg{height:51px!important;width:auto!important;max-width:100%}
footer{display:block;border-top:1px solid #ebe8e2;font-size:12px;padding-top:10px;color:#69645b;text-align:left}
@media(max-width:900px){article{grid-template-columns:repeat(3,1fr)}}
@media(max-width:670px){main{padding:0 9px}nav{flex-wrap:wrap;flex-direction:column;padding:10px;gap:6px}b{font-size:16px}button,select{padding:7px;font-size:13px}nav div{gap:3px;flex-wrap:wrap;justify-content:center}nav button,nav select{padding:7px 5px;font-size:12px}article{grid-template-columns:repeat(2,1fr);gap:8px}.tile{padding:11px}section{font-size:12px;margin:14px 0}svg{height:39px!important}.art{height:68px}footer{font-size:11px}}
</style>
<header><nav><b><em>32</em>文字动效</b><div><select aria-label="主题">OPTIONS</select><button id="depth">立体对照</button><button id="speed">慢放</button><button id="pause">暂停</button><button id="restart">重播</button></div></nav></header>
<main><section><span>点字样重播 · 立体款可切换对照</span><span>01 – 07 新增</span></section><article></article></main>
TEMPLATES
<script>
const $=s=>document.querySelector(s),rows=()=>Array.from(document.querySelectorAll('article svg'));
let depth=false, slow=false, stopped=matchMedia('(prefers-reduced-motion:reduce)').matches;
function sync(){
 for(let s of rows())stopped?s.pauseAnimations():s.unpauseAnimations();
 $('#pause').textContent=stopped?'继续':'暂停';
}
function show(){
 let t=document.querySelectorAll('template')[$('select').selectedIndex];
 document.body.style.setProperty('--accent',t.dataset.color);
 $('article').replaceChildren(t.content.cloneNode(true));
 $('article').classList.toggle('compare',depth);
 $('section').firstElementChild.textContent=depth?'同一动作对照 · 点字样重播':'点字样重播 · 立体款可切换对照';
 $('section').lastElementChild.textContent=depth?'左平面 · 右立体':'01 – 07 新增';
 document.querySelectorAll('article .tile').forEach(b=>{if(depth?!b.dataset.layer:b.dataset.layer==='flat')b.remove()});
 if(slow)document.querySelectorAll('article [dur]').forEach(a=>a.setAttribute('dur',(2.5*parseFloat(a.getAttribute('dur')))+'s'));
 rows().forEach(s=>{s.setCurrentTime(stopped?1.6:0);s.closest('button').onclick=()=>{s.setCurrentTime(0);s.unpauseAnimations();if(stopped){const began=performance.now();s._start=began;setTimeout(()=>{if(stopped&&began===s._start)s.pauseAnimations()},slow?11500:4600)}}});
 sync();
}
$('#depth').onclick=()=>{depth=!depth;$('#depth').textContent=depth?'看全部':'立体对照';show();scrollTo(0,0)};
if(location.hash==='#depth'){depth=true;$('#depth').textContent='看全部'}
$('select').onchange=show;$('#speed').onclick=()=>{slow=!slow;$('#speed').textContent=slow?'原速':'慢放';stopped=false;show()};
$('#restart').onclick=()=>{stopped=false;show()};$('#pause').onclick=()=>{stopped=!stopped;sync()};show();
</script></html>"""


def gallery():
    themes = json.loads(
        (Path(__file__).resolve().parents[1] / "themes" / "registry.json").read_text(
            encoding="utf-8"
        )
    )["themes"]
    options = ""
    templates = ""
    for theme in themes:
        options += f'<option>{escape(theme["name"])}</option>'
        templates += f'<template data-color="{escape(theme["primary_color"])}">'
        for n, (kind, (title, examples)) in enumerate(EFFECTS.items(), 1):
            words = examples.split()
            for layer in (["flat", "depth"] if kind in DEPTH else [""]):
                svg = kinetic(
                    words[0], kind, theme_id=theme["id"], depth=layer == "depth"
                )
                badge = {"flat": "2D", "depth": "3D", "": ""}[layer]
                templates += f'<button class="tile" data-layer="{layer}"><small><i>{n:02}<span class="badge">{badge}</span></i>{title}</small><span class="art">{svg}</span><footer>{" · ".join(words[1:3])}</footer></button>'
        templates += "</template>"
    return PAGE.replace("OPTIONS", options).replace("TEMPLATES", templates)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.parse_args().output.write_text(gallery(), encoding="utf-8")
