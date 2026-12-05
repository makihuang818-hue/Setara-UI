import json, random
random.seed(7)
BG='/_blob/7c4a5e053e074ae7432656ad5bd091e7'; BODY='/_blob/3da82f8e9e187195b7ae5c14093c6c76'
TAIL='/_blob/a7d47ab12544a5b2c9eb252531621489'; SPR='/_blob/e2b80e059cc6ceb11a2de7d286d1a35a'
icons=json.load(open('w/icons.json'))
apps=[]
EXTRA8='<span class="shine"></span><span class=\"spk\" style=\"left:25px;top:25px;width:11px;height:11px;animation-delay:0s\"></span><span class=\"spk\" style=\"left:71px;top:30px;width:9px;height:9px;animation-delay:-0.7s\"></span><span class=\"spk\" style=\"left:68px;top:68px;width:12px;height:12px;animation-delay:-1.3s\"></span><span class=\"spk\" style=\"left:28px;top:64px;width:8px;height:8px;animation-delay:-1.9s\"></span><span class=\"spk\" style=\"left:50px;top:22px;width:7px;height:7px;animation-delay:-0.4s\"></span>'
for i,ic in enumerate(icons):
  d=round(random.uniform(5.2,7.8),2); dl=round(-random.uniform(0,7),2); amp=random.choice(['fa','fb'])
  apps.append(f'''<button type="button" class="app {amp}"{' onClick="{{openStudio}}" aria-label="Open jazz In studio"' if i==16 else ''} style="left: {ic['x']}px; top: {ic['y']}px; animation-duration: {d}s; animation-delay: {dl}s"><span class="tile" style="background-position: -{i*110}px 0">{'<span class="firefx"></span>' if i==3 else (EXTRA8 if i==8 else ('<span class="lcfx"></span>' if i==14 else ({6:'<span class="stm"><i></i><i></i><i></i></span>',2:'<span class="cfx cfx-set"></span>',12:'<span class="cfx cfx-drg"></span>'}.get(i,''))))}</span><span class="lbl" style="top: {ic['ly']-ic['y']-10}px">{ic['name'].replace('&','&amp;')}</span></button>''')
apps.append(f'<div class="app fa orig-w" style="left: 145px; top: 98px; animation-duration: 6.4s; animation-delay: -2.1s"><span class="tile keep" style="width: 110px; height: 110px; background-position: -1870px 0"></span></div>')
apps.append(f'<div class="app fb orig-w" style="left: 276px; top: 96px; animation-duration: 5.8s; animation-delay: -4s"><span class="tile keep" style="width: 90px; height: 90px; background-position: -1980px 0"></span><span class="lbl" style="top: 87px; left: -55px">clock</span></div>')
petals=[]
for i in range(16):
  x=random.randint(-50,1900); s=random.randint(7,13); d=round(random.uniform(14,24),1); dl=round(-random.uniform(0,24),1)
  petals.append(f'<span class="petal" style="left: {x}px; width: {s}px; height: {round(s*0.62)}px; animation-duration: {d}s, {round(d/5,1)}s; animation-delay: {dl}s, {dl}s"></span>')
flies=[]
for i in range(10):
  x=random.randint(380,1550); y=random.randint(420,640); d=round(random.uniform(6,11),1); dl=round(-random.uniform(0,10),1)
  flies.append(f'<span class="fly" style="left: {x}px; top: {y}px; animation-duration: {d}s, {round(d/2.3,1)}s; animation-delay: {dl}s, {dl}s"></span>')
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Living desktop</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600&amp;family=Rubik:wght@800&amp;family=DM+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
.stage{{background:url({BG}) center/100% 100% no-repeat}}
.tile{{background-image:url({SPR})}}
.body-img{{background:url({BODY}) 0 0/320px 425px no-repeat}}
.tail-img{{background:url({TAIL}) 0 0/320px 425px no-repeat}}
.app{{position:absolute;width:104px;height:104px;padding:0;border:0;background:none;cursor:pointer;animation:fa 6s ease-in-out infinite;will-change:transform}}
.app.fb{{animation-name:fb}}
.tile{{position:absolute;left:0;top:0;width:104px;height:104px;background-repeat:no-repeat;transition:transform .35s cubic-bezier(.3,1.5,.5,1),filter .35s}}
.app:hover .tile,.app:focus-visible .tile{{transform:translateY(-4px) scale(1.06);filter:drop-shadow(0 8px 10px rgba(60,10,60,.35)) brightness(1.05)}}
.app:focus-visible{{outline:none}}
.lbl{{position:absolute;left:-48px;width:200px;text-align:center;font:500 13.5px/20px Inter,system-ui,sans-serif;color:#fff;text-shadow:0 1px 2px rgba(40,0,40,.55),0 0 6px rgba(40,0,40,.25);white-space:nowrap;pointer-events:none}}
.tile{{transition:transform .35s cubic-bezier(.3,1.5,.5,1),filter .35s}}
.s-mix .tile:not(.keep){{background-image:url(/_blob/13432e05bc9963384bd25d0ef294c85a);background-size:1870px 110px}}
.s-mix.v1 .tile:not(.keep){{background-image:url(/_blob/2bc607c0b6a1cddba55e5cffa9098a6f)}}
.s-mix.v2 .tile:not(.keep){{background-image:url(/_blob/6e4b942ea17070d16118d75c77127353)}}
.pills{{padding:4px;border-radius:999px;background:#2c2230;border:1px solid #3d3042}}
.pill{{border:0;border-radius:999px;padding:0 18px;height:34px;font:600 13.5px/34px Inter,system-ui,sans-serif;color:#e6d8ea;background:transparent;cursor:pointer;transition:background .25s,color .25s}}
.pill:hover{{background:#3d3042;color:#fff}}
.pill.on{{background:#f4c6e4;color:#4a1640;box-shadow:0 2px 8px rgba(0,0,0,.3)}}
.pill:focus-visible{{outline:2px solid #fff;outline-offset:2px}}
.firefx{{display:none;position:absolute;left:32px;top:19px;width:40px;height:56px;background:url(/_blob/9003942758048cb0febf095f6737744a) center/100% 100% no-repeat;filter:drop-shadow(0 0 4px rgba(255,70,40,.55));pointer-events:none}}.s-mix.v2 .firefx{{display:block}}.spk{{position:absolute;pointer-events:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 7 7' shape-rendering='crispEdges'%3E%3Cpath fill='%23fff' d='M3 0h1v2h1v1h2v1H5v1H4v2H3V5H2V4H0V3h2V2h1z'/%3E%3Cpath fill='%2397f4ff' d='M3 3h1v1H3z'/%3E%3C/svg%3E") center/100% 100% no-repeat;transform:scale(0);animation:spk 2.2s ease-in-out infinite;filter:drop-shadow(0 0 3px rgba(150,240,255,.9))}}@keyframes spk{{0%,55%,100%{{transform:scale(0) rotate(0)}}70%{{transform:scale(1) rotate(45deg)}}82%{{transform:scale(.55) rotate(90deg)}}}}.shine{{position:absolute;left:20px;top:20px;width:64px;height:64px;border-radius:15px;overflow:hidden;pointer-events:none;background:linear-gradient(115deg,transparent 35%,rgba(190,250,255,.35) 47%,rgba(255,255,255,.55) 50%,rgba(190,250,255,.35) 53%,transparent 65%) no-repeat;background-size:300% 100%;animation:shn 3.4s ease-in-out infinite;mix-blend-mode:screen}}@keyframes shn{{0%,40%{{background-position:120% 0}}75%,100%{{background-position:-20% 0}}}}.lcfx{{position:absolute;left:20px;top:20px;width:64px;height:64px;border-radius:15px;background:url(/_blob/8b7cab5de329620d5151b5e3db6497ec) center/100% 100% no-repeat;pointer-events:none}}.cfx{{position:absolute;left:0;top:0;width:110px;height:110px;background:center/110px 110px no-repeat;pointer-events:none;image-rendering:pixelated}}.cfx-set{{background-image:url(/_blob/b46d4d89b373c565c0ab92378e6c3909)}}.cfx-drg{{background-image:url(/_blob/fc3e893213d9819eb5d8d5839a91a009)}}.stm{{position:absolute;left:34px;top:6px;width:38px;height:52px;pointer-events:none;z-index:2}}.stm i{{position:absolute;bottom:0;width:11px;height:30px;border-radius:50%;border-left:4.5px solid rgba(255,255,255,.95);filter:blur(1.4px) drop-shadow(0 0 3px rgba(120,90,70,.35));opacity:0;animation:stm 3.2s ease-in-out infinite}}.stm i:nth-child(1){{left:4px}}.stm i:nth-child(2){{left:13px;animation-delay:-1.07s;height:34px}}.stm i:nth-child(3){{left:22px;animation-delay:-2.13s}}@keyframes stm{{0%{{transform:translateY(8px) scaleX(1) skewX(0);opacity:0}}25%{{opacity:.85}}50%{{transform:translateY(-6px) scaleX(-1) skewX(12deg)}}80%{{opacity:.35}}100%{{transform:translateY(-14px) scaleX(1) skewX(-10deg);opacity:0}}}}@media (prefers-reduced-motion:reduce){{.stm i{{animation:none;opacity:.5}}}}.mixw{{display:none}}.s-mix .mixw{{display:block}}.s-mix .orig-w{{display:none}}
.goal{{position:absolute;left:146px;top:86px;width:136px;box-sizing:border-box;padding:11px 12px 10px;border-radius:20px;background:#fff;box-shadow:0 6px 0 #e3d7de,0 10px 22px rgba(80,10,60,.35);transform:rotate(-3deg);animation:gfl 6.4s ease-in-out infinite;font-family:Rubik,Inter,sans-serif;color:#ff3d8b}}
@keyframes gfl{{0%,100%{{transform:rotate(-3deg) translateY(0)}}50%{{transform:rotate(-2deg) translateY(-3px)}}}}
.goal.won{{animation:wob .5s ease-in-out infinite}}
@keyframes wob{{0%,100%{{transform:rotate(-4deg) scale(1.02)}}50%{{transform:rotate(3deg) scale(1.05)}}}}
.gtop{{display:flex;justify-content:space-between;align-items:center;font:800 10px/14px Rubik,Inter,sans-serif;letter-spacing:.04em}}
.gchip{{background:#ff3d8b;color:#ffe14d;border-radius:99px;padding:1px 6px}}
.gbig{{font:800 30px/32px Rubik,Inter,sans-serif;margin:4px 0 0;letter-spacing:-.02em}}
.gbig small{{font-size:11px;letter-spacing:0;margin-left:4px}}
.gdots{{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:3px;margin:7px 0 6px}}
.gd{{width:11px;height:11px;padding:0;border-radius:50%;border:2px solid #ff3d8b;background:#fff;cursor:pointer;transition:transform .2s cubic-bezier(.3,1.8,.5,1),background .2s}}
.gd:hover{{transform:scale(1.35)}}.gd.on{{background:#ff3d8b}}
.gd:focus-visible{{outline:2px solid #1f3fe0;outline-offset:1px}}
.gfoot{{font:700 10px/12px Rubik,Inter,sans-serif;color:#c2186a}}
.clk{{position:absolute;left:298px;top:84px;width:100px;height:116px;padding:0;border:0;background:none;cursor:pointer;animation:fb 5.8s ease-in-out infinite;transform-origin:50% 90%}}
.clk.ring{{animation:ring .12s linear infinite}}
@keyframes ring{{0%,100%{{transform:rotate(-6deg)}}50%{{transform:rotate(6deg)}}}}
.clk .lbl{{top:100px;left:-50px}}
.crit{{position:absolute;z-index:3;animation:dA 9s ease-in-out infinite;will-change:transform}}
.crit-in{{display:block;animation:bob 3.6s ease-in-out infinite;transition:transform .3s cubic-bezier(.3,1.8,.5,1)}}
.crit:hover .crit-in{{transform:scale(1.35) rotate(20deg)}}
.crit svg{{display:block}}
@keyframes dA{{0%,100%{{transform:translate(0,0)}}33%{{transform:translate(3px,-2px)}}66%{{transform:translate(-3px,2px)}}}}
@keyframes bob{{0%,100%{{transform:translateY(0) rotate(-6deg)}}50%{{transform:translateY(-7px) rotate(6deg)}}}}
@keyframes fa{{0%,100%{{transform:translate(0,0) rotate(0)}}50%{{transform:translate(0,-3px) rotate(.6deg)}}}}
@keyframes fb{{0%,100%{{transform:translate(0,-1px) rotate(0)}}50%{{transform:translate(1px,2px) rotate(-.6deg)}}}}
.char{{position:absolute;left:870px;top:115px;width:320px;height:425px;transform-origin:150px 418px;animation:breathe 4.4s ease-in-out infinite;cursor:pointer;border:0;padding:0;background:none}}
.char>span{{position:absolute;inset:0}}
.sway{{transform-origin:150px 418px;animation:sway 9s ease-in-out infinite}}
.tail-img{{transform-origin:262px 336px;animation:tail 3.8s ease-in-out infinite}}
.hop{{animation:hop .7s cubic-bezier(.3,.7,.4,1)}}
@keyframes breathe{{0%,100%{{transform:scale(1,1)}}50%{{transform:scale(.996,1.013)}}}}
@keyframes sway{{0%,100%{{transform:rotate(-.5deg)}}50%{{transform:rotate(.7deg)}}}}
@keyframes tail{{0%,100%{{transform:rotate(-2.2deg)}}50%{{transform:rotate(2.6deg)}}}}
@keyframes hop{{0%{{transform:translateY(0) scale(1.02,.97)}}35%{{transform:translateY(-18px) scale(.98,1.03)}}70%{{transform:translateY(0) scale(1.03,.97)}}100%{{transform:none}}}}
.petal{{position:absolute;top:-30px;background:#ffc3d8;border-radius:80% 0 80% 0;opacity:.85;animation:fall 18s linear infinite,flut 3.6s ease-in-out infinite alternate;pointer-events:none}}
@keyframes fall{{0%{{top:-30px;margin-left:0}}100%{{top:950px;margin-left:220px}}}}
@keyframes flut{{0%{{transform:rotate(-30deg) scaleX(1)}}100%{{transform:rotate(60deg) scaleX(.4)}}}}
.fly{{position:absolute;width:5px;height:5px;border-radius:50%;background:#fff6c8;box-shadow:0 0 8px 3px rgba(255,236,160,.7);animation:drift 8s ease-in-out infinite alternate,blink 3.5s ease-in-out infinite;pointer-events:none}}
@keyframes drift{{0%{{transform:translate(0,0)}}100%{{transform:translate(28px,-22px)}}}}
@keyframes blink{{0%,100%{{opacity:0}}50%{{opacity:.9}}}}
.rays{{position:absolute;left:240px;top:-40px;width:520px;height:560px;background:repeating-linear-gradient(105deg,transparent 0 40px,rgba(255,230,190,.16) 40px 70px,transparent 70px 120px);transform:skewX(-14deg);mix-blend-mode:screen;filter:blur(10px);animation:rays 7s ease-in-out infinite;pointer-events:none;-webkit-mask:linear-gradient(#000,transparent);mask:linear-gradient(#000,transparent)}}
@keyframes rays{{0%,100%{{opacity:.35}}50%{{opacity:.9}}}}
.water{{position:absolute;left:0;right:0;top:700px;bottom:0;background:repeating-linear-gradient(0deg,rgba(255,220,240,0) 0 9px,rgba(255,220,240,.10) 9px 11px);background-size:100% 22px;mix-blend-mode:soft-light;animation:ripple 5s linear infinite;pointer-events:none;-webkit-mask:linear-gradient(transparent,#000 30%);mask:linear-gradient(transparent,#000 30%)}}
@keyframes ripple{{0%{{background-position:0 0;transform:skewX(0)}}50%{{transform:skewX(3deg)}}100%{{background-position:0 22px;transform:skewX(0)}}}}
STUDIOCSS
@media (prefers-reduced-motion:reduce){{.crit,.crit-in,.app,.char,.sway,.tail-img,.petal,.fly,.rays,.water{{animation:none!important}}}}
</style>
</helmet>
<div class="s-mix v2 {{{{scrCls}}}} {{{{panCls}}}}" style="width: 2000px; height: 1003px; background: transparent; font-family: Inter, system-ui, sans-serif; overflow: hidden; position: relative">
<div class="zclip"><div class="zw" style="transform: {{{{zoomT}}}}">
<div class="stage" style="position: relative; width: 2000px; height: 911px; transform: scaleY(1.0352); transform-origin: 0 0; overflow: hidden; font-family: Inter, system-ui, sans-serif">
<div class="rays"></div>
<div class="water"></div>
{chr(10).join(flies)}
<button type="button" class="char {{{{hopCls}}}}" aria-label="Pet the character" onClick="{{{{hop}}}}"><span class="sway"><span class="tail-img" style="position: absolute; inset: 0"></span><span class="body-img" style="position: absolute; inset: 0"></span></span></button>
{chr(10).join(apps)}
<svg width="0" height="0" style="position: absolute" aria-hidden="true"><defs><filter id="critglow" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.6" flood-color="#6a2a6a" flood-opacity=".35"/></filter></defs></svg>
<span class="crit" style="left: 493px; top: 623px; animation-delay: 0.0s"><span class="crit-in" style="animation-delay: 0.00s"><svg width="34" height="34" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ffffff"/><circle cx="28.2" cy="15.2" r="8.2" fill="#ffffff"/><circle cx="28.2" cy="24.8" r="8.2" fill="#ffffff"/><circle cx="20.0" cy="29.5" r="8.2" fill="#ffffff"/><circle cx="11.8" cy="24.8" r="8.2" fill="#ffffff"/><circle cx="11.8" cy="15.2" r="8.2" fill="#ffffff"/><circle cx="20" cy="20" r="11" fill="#ffffff"/></g><ellipse cx="15.5" cy="19.5" rx="2.4" ry="2.8" fill="#1d1430"/><circle cx="16.3" cy="18.5" r=".95" fill="#fff"/><ellipse cx="24.5" cy="19.5" rx="2.4" ry="2.8" fill="#1d1430"/><circle cx="25.3" cy="18.5" r=".95" fill="#fff"/><path d="M18.2 23.4q1.8 1.8 3.6 0" stroke="#1d1430" stroke-width="1.2" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 510px; top: 678px; animation-delay: -0.9s"><span class="crit-in" style="animation-delay: -0.28s"><svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ffe3ee"/><circle cx="29.0" cy="17.1" r="8.2" fill="#ffe3ee"/><circle cx="25.6" cy="27.7" r="8.2" fill="#ffe3ee"/><circle cx="14.4" cy="27.7" r="8.2" fill="#ffe3ee"/><circle cx="11.0" cy="17.1" r="8.2" fill="#ffe3ee"/><circle cx="20" cy="20" r="11" fill="#ffe3ee"/></g><path d="M15.6 17.4l1 2.2 2.3.3-1.7 1.6.4 2.3-2-1.1-2 1.1.4-2.3-1.7-1.6 2.3-.3z" fill="#1d1430"/><path d="M24.4 17.4l1 2.2 2.3.3-1.7 1.6.4 2.3-2-1.1-2 1.1.4-2.3-1.7-1.6 2.3-.3z" fill="#1d1430"/><ellipse cx="20" cy="24.4" rx="1.2" ry="1.5" fill="#1d1430"/></svg></span></span>
<span class="crit" style="left: 561px; top: 728px; animation-delay: -1.8s"><span class="crit-in" style="animation-delay: -0.56s"><svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ece3ff"/><circle cx="28.2" cy="15.2" r="8.2" fill="#ece3ff"/><circle cx="28.2" cy="24.8" r="8.2" fill="#ece3ff"/><circle cx="20.0" cy="29.5" r="8.2" fill="#ece3ff"/><circle cx="11.8" cy="24.8" r="8.2" fill="#ece3ff"/><circle cx="11.8" cy="15.2" r="8.2" fill="#ece3ff"/><circle cx="20" cy="20" r="11" fill="#ece3ff"/></g><path d="M13.5 20q2-3 4 0M22.5 20q2-3 4 0" stroke="#1d1430" stroke-width="1.5" fill="none" stroke-linecap="round"/><path d="M17.6 23.4q1.2 1.4 2.4 0q1.2 1.4 2.4 0" stroke="#1d1430" stroke-width="1.1" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 645px; top: 775px; animation-delay: -2.7s"><span class="crit-in" style="animation-delay: -0.84s"><svg width="34" height="34" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#fff3d6"/><circle cx="29.0" cy="17.1" r="8.2" fill="#fff3d6"/><circle cx="25.6" cy="27.7" r="8.2" fill="#fff3d6"/><circle cx="14.4" cy="27.7" r="8.2" fill="#fff3d6"/><circle cx="11.0" cy="17.1" r="8.2" fill="#fff3d6"/><circle cx="20" cy="20" r="11" fill="#fff3d6"/></g><ellipse cx="15.5" cy="19.5" rx="2.2" ry="2.6" fill="#1d1430"/><circle cx="16.3" cy="18.6" r=".8" fill="#fff"/><path d="M22.5 20q2-2.6 4 0" stroke="#1d1430" stroke-width="1.5" fill="none" stroke-linecap="round"/><path d="M18.2 23.4q1.8 1.8 3.6 0" stroke="#1d1430" stroke-width="1.2" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 752px; top: 808px; animation-delay: -3.6s"><span class="crit-in" style="animation-delay: -1.12s"><svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ddf5ea"/><circle cx="28.2" cy="15.2" r="8.2" fill="#ddf5ea"/><circle cx="28.2" cy="24.8" r="8.2" fill="#ddf5ea"/><circle cx="20.0" cy="29.5" r="8.2" fill="#ddf5ea"/><circle cx="11.8" cy="24.8" r="8.2" fill="#ddf5ea"/><circle cx="11.8" cy="15.2" r="8.2" fill="#ddf5ea"/><circle cx="20" cy="20" r="11" fill="#ddf5ea"/></g><ellipse cx="16" cy="19.5" rx="2.3" ry="2.7" fill="#1d1430"/><circle cx="17" cy="18.7" r="1" fill="#fff"/><ellipse cx="24.5" cy="19.5" rx="2.3" ry="2.7" fill="#1d1430"/><circle cx="25.5" cy="18.7" r="1" fill="#fff"/><path d="M18.2 23.4q1.8 1.8 3.6 0" stroke="#1d1430" stroke-width="1.2" fill="none" stroke-linecap="round"/></svg></span></span>
<span class="crit" style="left: 876px; top: 829px; animation-delay: -4.5s"><span class="crit-in" style="animation-delay: -1.40s"><svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#dfeaff"/><circle cx="29.0" cy="17.1" r="8.2" fill="#dfeaff"/><circle cx="25.6" cy="27.7" r="8.2" fill="#dfeaff"/><circle cx="14.4" cy="27.7" r="8.2" fill="#dfeaff"/><circle cx="11.0" cy="17.1" r="8.2" fill="#dfeaff"/><circle cx="20" cy="20" r="11" fill="#dfeaff"/></g><ellipse cx="15.5" cy="19.5" rx="2.4" ry="2.8" fill="#1d1430"/><circle cx="16.3" cy="18.5" r=".95" fill="#fff"/><ellipse cx="24.5" cy="19.5" rx="2.4" ry="2.8" fill="#1d1430"/><circle cx="25.3" cy="18.5" r=".95" fill="#fff"/><path d="M17.6 23.4q1.2 1.4 2.4 0q1.2 1.4 2.4 0" stroke="#1d1430" stroke-width="1.1" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 1013px; top: 838px; animation-delay: -5.4s"><span class="crit-in" style="animation-delay: -1.68s"><svg width="34" height="34" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#fff"/><circle cx="28.2" cy="15.2" r="8.2" fill="#fff"/><circle cx="28.2" cy="24.8" r="8.2" fill="#fff"/><circle cx="20.0" cy="29.5" r="8.2" fill="#fff"/><circle cx="11.8" cy="24.8" r="8.2" fill="#fff"/><circle cx="11.8" cy="15.2" r="8.2" fill="#fff"/><circle cx="20" cy="20" r="11" fill="#fff"/></g><path d="M15.6 17.4l1 2.2 2.3.3-1.7 1.6.4 2.3-2-1.1-2 1.1.4-2.3-1.7-1.6 2.3-.3z" fill="#1d1430"/><path d="M24.4 17.4l1 2.2 2.3.3-1.7 1.6.4 2.3-2-1.1-2 1.1.4-2.3-1.7-1.6 2.3-.3z" fill="#1d1430"/><ellipse cx="20" cy="24.4" rx="1.2" ry="1.5" fill="#1d1430"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 1147px; top: 830px; animation-delay: -6.3s"><span class="crit-in" style="animation-delay: -1.96s"><svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ffffff"/><circle cx="29.0" cy="17.1" r="8.2" fill="#ffffff"/><circle cx="25.6" cy="27.7" r="8.2" fill="#ffffff"/><circle cx="14.4" cy="27.7" r="8.2" fill="#ffffff"/><circle cx="11.0" cy="17.1" r="8.2" fill="#ffffff"/><circle cx="20" cy="20" r="11" fill="#ffffff"/></g><path d="M13.5 20q2-3 4 0M22.5 20q2-3 4 0" stroke="#1d1430" stroke-width="1.5" fill="none" stroke-linecap="round"/><path d="M18.2 23.4q1.8 1.8 3.6 0" stroke="#1d1430" stroke-width="1.2" fill="none" stroke-linecap="round"/></svg></span></span>
<span class="crit" style="left: 1271px; top: 807px; animation-delay: -7.2s"><span class="crit-in" style="animation-delay: -2.24s"><svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ffe3ee"/><circle cx="28.2" cy="15.2" r="8.2" fill="#ffe3ee"/><circle cx="28.2" cy="24.8" r="8.2" fill="#ffe3ee"/><circle cx="20.0" cy="29.5" r="8.2" fill="#ffe3ee"/><circle cx="11.8" cy="24.8" r="8.2" fill="#ffe3ee"/><circle cx="11.8" cy="15.2" r="8.2" fill="#ffe3ee"/><circle cx="20" cy="20" r="11" fill="#ffe3ee"/></g><ellipse cx="15.5" cy="19.5" rx="2.4" ry="2.8" fill="#1d1430"/><circle cx="16.3" cy="18.5" r=".95" fill="#fff"/><ellipse cx="24.5" cy="19.5" rx="2.4" ry="2.8" fill="#1d1430"/><circle cx="25.3" cy="18.5" r=".95" fill="#fff"/><path d="M17.6 23.4q1.2 1.4 2.4 0q1.2 1.4 2.4 0" stroke="#1d1430" stroke-width="1.1" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 1381px; top: 775px; animation-delay: -8.1s"><span class="crit-in" style="animation-delay: -2.52s"><svg width="34" height="34" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ece3ff"/><circle cx="29.0" cy="17.1" r="8.2" fill="#ece3ff"/><circle cx="25.6" cy="27.7" r="8.2" fill="#ece3ff"/><circle cx="14.4" cy="27.7" r="8.2" fill="#ece3ff"/><circle cx="11.0" cy="17.1" r="8.2" fill="#ece3ff"/><circle cx="20" cy="20" r="11" fill="#ece3ff"/></g><ellipse cx="15.5" cy="19.5" rx="2.2" ry="2.6" fill="#1d1430"/><circle cx="16.3" cy="18.6" r=".8" fill="#fff"/><path d="M22.5 20q2-2.6 4 0" stroke="#1d1430" stroke-width="1.5" fill="none" stroke-linecap="round"/><path d="M18.2 23.4q1.8 1.8 3.6 0" stroke="#1d1430" stroke-width="1.2" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 1462px; top: 730px; animation-delay: -9.0s"><span class="crit-in" style="animation-delay: -2.80s"><svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#fff3d6"/><circle cx="28.2" cy="15.2" r="8.2" fill="#fff3d6"/><circle cx="28.2" cy="24.8" r="8.2" fill="#fff3d6"/><circle cx="20.0" cy="29.5" r="8.2" fill="#fff3d6"/><circle cx="11.8" cy="24.8" r="8.2" fill="#fff3d6"/><circle cx="11.8" cy="15.2" r="8.2" fill="#fff3d6"/><circle cx="20" cy="20" r="11" fill="#fff3d6"/></g><ellipse cx="16" cy="19.5" rx="2.3" ry="2.7" fill="#1d1430"/><circle cx="17" cy="18.7" r="1" fill="#fff"/><ellipse cx="24.5" cy="19.5" rx="2.3" ry="2.7" fill="#1d1430"/><circle cx="25.5" cy="18.7" r="1" fill="#fff"/><ellipse cx="20" cy="24.4" rx="1.2" ry="1.5" fill="#1d1430"/></svg></span></span>
<span class="crit" style="left: 1513px; top: 677px; animation-delay: -9.9s"><span class="crit-in" style="animation-delay: -3.08s"><svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#ddf5ea"/><circle cx="29.0" cy="17.1" r="8.2" fill="#ddf5ea"/><circle cx="25.6" cy="27.7" r="8.2" fill="#ddf5ea"/><circle cx="14.4" cy="27.7" r="8.2" fill="#ddf5ea"/><circle cx="11.0" cy="17.1" r="8.2" fill="#ddf5ea"/><circle cx="20" cy="20" r="11" fill="#ddf5ea"/></g><path d="M15.6 17.4l1 2.2 2.3.3-1.7 1.6.4 2.3-2-1.1-2 1.1.4-2.3-1.7-1.6 2.3-.3z" fill="#1d1430"/><path d="M24.4 17.4l1 2.2 2.3.3-1.7 1.6.4 2.3-2-1.1-2 1.1.4-2.3-1.7-1.6 2.3-.3z" fill="#1d1430"/><path d="M18.2 23.4q1.8 1.8 3.6 0" stroke="#1d1430" stroke-width="1.2" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<span class="crit" style="left: 1533px; top: 623px; animation-delay: -10.8s"><span class="crit-in" style="animation-delay: -3.36s"><svg width="34" height="34" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#critglow)"><circle cx="20.0" cy="10.5" r="8.2" fill="#dfeaff"/><circle cx="28.2" cy="15.2" r="8.2" fill="#dfeaff"/><circle cx="28.2" cy="24.8" r="8.2" fill="#dfeaff"/><circle cx="20.0" cy="29.5" r="8.2" fill="#dfeaff"/><circle cx="11.8" cy="24.8" r="8.2" fill="#dfeaff"/><circle cx="11.8" cy="15.2" r="8.2" fill="#dfeaff"/><circle cx="20" cy="20" r="11" fill="#dfeaff"/></g><path d="M13.5 20q2-3 4 0M22.5 20q2-3 4 0" stroke="#1d1430" stroke-width="1.5" fill="none" stroke-linecap="round"/><path d="M17.6 23.4q1.2 1.4 2.4 0q1.2 1.4 2.4 0" stroke="#1d1430" stroke-width="1.1" fill="none" stroke-linecap="round"/><ellipse cx="12.6" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/><ellipse cx="27.4" cy="23" rx="2" ry="1.2" fill="#ff9ab8" opacity=".7"/></svg></span></span>
<div class="mixw">
<div class="{{{{goalCls}}}}">
<div class="gtop"><span>DEC GOAL</span><span class="gchip">{{{{daysLeft}}}}d left</span></div>
<p class="gbig">{{{{done}}}}/16<small>posts</small></p>
<div class="gdots"><sc-for list="{{{{dots}}}}" as="d" hint-placeholder-count="16"><button type="button" class="{{{{d.cls}}}}" aria-label="{{{{d.label}}}}" onClick="{{{{d.pick}}}}"></button></sc-for></div>
<div class="gfoot">{{{{goalNote}}}}</div>
</div>
<button type="button" class="{{{{clkCls}}}}" aria-label="Ring the alarm clock" onClick="{{{{ring}}}}">
<svg width="100" height="100" viewBox="0 0 100 100" aria-hidden="true" style="overflow: visible">
<defs><filter id="clkpix" x="-10%" y="-10%" width="125%" height="125%" filterUnits="userSpaceOnUse"><feFlood x="1" y="1" width="1" height="1" flood-color="#000"/><feComposite width="3" height="3"/><feTile result="grid"/><feComposite in="SourceGraphic" in2="grid" operator="in"/><feMorphology operator="dilate" radius="1.5" result="px"/><feFlood flood-color="#000"/><feComposite in2="px" operator="in"/><feOffset dx="4" dy="4" result="sh"/><feMerge><feMergeNode in="sh"/><feMergeNode in="px"/></feMerge></filter>
<clipPath id="clkface"><circle cx="50" cy="56" r="40"/></clipPath></defs>
<g filter="url(#clkpix)">
<path d="M22 84 L14 96 M78 84 L86 96" stroke="#141110" stroke-width="6" stroke-linecap="round"/>
<path d="M14 30 A16 16 0 0 1 36 10 Z" fill="#c6ff3d" stroke="#141110" stroke-width="4" stroke-linejoin="round"/>
<path d="M86 30 A16 16 0 0 0 64 10 Z" fill="#c6ff3d" stroke="#141110" stroke-width="4" stroke-linejoin="round"/>
<rect x="46" y="8" width="8" height="9" rx="2" fill="#141110"/>
<circle cx="50" cy="56" r="40" fill="#ff3d8b" stroke="#141110" stroke-width="4"/>
<circle cx="50" cy="56" r="31" fill="#fff6d6"/>

<g stroke="#ff3d8b" stroke-width="3" stroke-linecap="round"><path d="M50 29v5M50 78v5M23 56h5M72 56h5"/></g>

<line x1="50" y1="56" x2="50" y2="39" stroke="#141110" stroke-width="5" stroke-linecap="round" transform="rotate({{{{hDeg}}}} 50 56)"/>
<line x1="50" y1="56" x2="50" y2="32" stroke="#141110" stroke-width="3.4" stroke-linecap="round" transform="rotate({{{{mDeg}}}} 50 56)"/>
<line x1="50" y1="62" x2="50" y2="30" stroke="#ff3d8b" stroke-width="1.8" stroke-linecap="round" transform="rotate({{{{sDeg}}}} 50 56)"/>
<circle cx="50" cy="56" r="4" fill="#ffe14d" stroke="#141110" stroke-width="2"/>
</g>
</svg>
<span class="lbl">clock</span>
</button>
</div>
{chr(10).join(petals)}
</div>
STUDIOHTML
</div></div>
ZOOMCTL
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":2000,"height":1003}}}}'>
class Component extends DCLogic {{
  componentDidMount() {{ this.tick = setInterval(() => this.setState({{ now: Date.now() }}), 1000); this.onKey = (e) => {{ if (e.key === 'Escape' && this.state && this.state.goal) this.setState({{ goal: false }}); }}; window.addEventListener('keydown', this.onKey);
ZOOMMOUNT  }}
  componentWillUnmount() {{ clearInterval(this.tick); window.removeEventListener('keydown', this.onKey);
ZOOMUNMOUNT  }}
  renderVals() {{
    const st = this.state || {{}};
    const d = new Date(st.now || Date.now());
    const sec = d.getSeconds(), min = d.getMinutes(), hr = d.getHours() % 12;
    const today = new Date(d.getFullYear(), d.getMonth(), d.getDate());
    const daysLeft = Math.max(0, Math.round((new Date(d.getFullYear(), 11, 29) - today) / 864e5));
    const done = st.done || 0;
    const ver = st.ver || 'v2';
    const dots = Array.from({{ length: 16 }}, (_, i) => ({{
      cls: i < done ? 'gd on' : 'gd',
      label: 'Post ' + (i + 1) + (i < done ? ' done' : ''),
      pick: () => this.setState({{ done: i === done - 1 ? i : i + 1 }})
    }}));
    return {{
      dots, done, daysLeft,
ZOOMVALS
STUDIOJS      goalCls: done >= 16 ? 'goal won' : 'goal',
      goalNote: done >= 16 ? 'DONE! You did it' : 'by 29 Dec · tap a dot per post',
      dateNum: d.getDate(),
      hDeg: hr * 30 + min * 0.5, mDeg: min * 6 + sec * 0.1, sDeg: sec * 6,
      clkCls: (sec < 2 || st.ringing) ? 'clk ring' : 'clk',
      ring: () => {{ this.setState({{ ringing: true }}); setTimeout(() => this.setState({{ ringing: false }}), 900); }},
      hopCls: this.state && this.state.hopping ? 'hop' : '',
      hop: () => {{
        if (this.state && this.state.hopping) return;
        this.setState({{ hopping: true }});
        setTimeout(() => this.setState({{ hopping: false }}), 720);
      }}
    }};
  }}
}}
</script>
</body>
</html>
'''
html=html.replace('STUDIOCSS',open('studio_css.txt').read()+'.hidden{display:none}.gl li .gt{font-weight:500;flex:1 1 auto;text-align:left}').replace('STUDIOHTML',open('studio_html.txt').read()).replace('STUDIOJS',open('js.txt').read().replace('GOALITEMS',open('studio_items.json').read()))
for k,f in (('ZOOMCTL','zoom_ctl.html'),('ZOOMMOUNT','zoom_mount.js'),('ZOOMUNMOUNT','zoom_unmount.js'),('ZOOMVALS','zoom_vals.js')): html=html.replace(k,open(f).read())
html=html.replace('.hidden{display:none}','.hidden{display:none}'+open('zoom.css').read()+open('goal2.css').read())
open('root/project/Main.dc.html','w').write(html)
import datetime
cj={"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Living desktop prototype","launch":{"view":"focused","file":"Main.dc.html"},"pages":[],"boards":{"Main.dc.html":{"x":0,"y":0,"w":2000,"h":1003,"title":"Living desktop","is_interactive":True}},"order":["Main.dc.html"],"notes":{},"designSystems":[]}
json.dump(cj,open('root/project/canvas.json','w'))
print(len(html))
