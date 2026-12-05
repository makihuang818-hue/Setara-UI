# Studio screen + month-goal panel + flower-textured right icons. Holes use {{x}} literally.
A={}  # filled by caller: name -> blob url
def build(A):
  CSS='''
.scr-home .studio{display:none}.scr-studio .stage{display:none}
.studio{position:relative;width:2000px;height:943px;overflow:hidden;background:#fffdf3;color:#191512;font-family:Inter,system-ui,sans-serif}
.studio *{box-sizing:border-box}
.studio .ab{position:absolute}
.mbar{position:absolute;left:0;top:0;width:2000px;height:38px;background:linear-gradient(90deg,#fae6c9,#f6e4d6 35%,#e6e6ea 70%,#dce6f2);display:flex;align-items:center;font:500 16.5px/38px Inter,sans-serif;gap:24px;padding-left:20px}
.mbar b{font-weight:700}
.notch{position:absolute;left:835px;top:0;width:331px;height:40px;background:#19110d;border-radius:0 0 18px 18px}
.mclock{position:absolute;right:22px;top:0;font:500 16.5px/38px Inter,sans-serif;word-spacing:4px}
.homebtn{position:absolute;border:0;background:none;padding:4px;cursor:pointer;border-radius:10px;transition:transform .3s cubic-bezier(.3,1.6,.5,1),background .2s}
.homebtn:hover{background:rgba(0,0,0,.06);transform:rotate(30deg)}
.homebtn:focus-visible{outline:2px solid #191512}
.ttl{position:absolute;left:75px;top:48px;font:500 17px/22px Inter,sans-serif}
.tabs{position:absolute;left:22px;top:92px;display:flex;align-items:center;gap:8px}
.tabp{height:28px;padding:0 11.5px;border:0;border-radius:99px;background:#f4f3e8;font:500 14.6px/28px Inter,sans-serif;color:#191512;cursor:pointer;transition:background .2s}
.tabp:hover{background:#e9e7d8}.tabp.on{background:#141211;color:#fff}
.tabp:focus-visible{outline:2px solid #191512;outline-offset:2px}
.sb{position:absolute;text-align:center;font:500 13.5px/18px Inter,sans-serif;border:0;background:none;padding:0;color:#191512}
.sb img{display:block;margin:0 auto 4px}
button.sb{cursor:pointer}button.sb img{transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
button.sb:hover img{transform:translateY(-3px) rotate(-3deg) scale(1.05)}
button.sb:focus-visible{outline:2px solid #191512;outline-offset:3px;border-radius:12px}
.work{position:absolute;left:22px;top:407px;width:101px;height:100px;border-radius:12px;background:#443730;color:#f4eee4;padding:10px 11px;font:400 12.5px/19px "DM Mono",monospace;box-shadow:0 0 0 2px #2a201b,0 6px 12px rgba(40,20,10,.18)}
.work b{font:500 14px/18px Inter,sans-serif;display:block;margin:0 0 5px}
.work div{display:flex;justify-content:space-between;color:#d6cbbd}.work div span:last-child{color:#fff}
.sm{font:500 12px/16px Inter,sans-serif;color:#191512}.sm i{font-style:normal;color:#7b776d}
.box{position:absolute;border:1.5px solid #efeee3;border-radius:16px;background:#fffffb}
.card{position:absolute;background:#fff;border:1.5px solid #ecebe1;border-radius:14px}
.colh{position:absolute;left:8px;right:8px;top:8px;height:26px;border-radius:9px;background:#f3f1e4;display:flex;align-items:center;padding:0 10px;font:600 12px/26px Inter,sans-serif;gap:8px}
.colh:before{content:"";width:9px;height:9px;border-radius:50%;background:#141211}
.colh span{margin-left:auto;font:400 12px/26px "DM Mono",monospace;color:#6f6b61}
.wc{position:absolute;left:4px;right:4px;background:#fff;border:1.5px solid #ecebe1;border-radius:10px;padding:10px 9px 8px;font:500 11.6px/17px Inter,sans-serif}
.wc.sel{border-color:#2b2723}
.wc p{margin:0 0 8px}.wc .f{display:flex;gap:8px;align-items:center;font:500 10px/14px Inter,sans-serif;color:#8a867b;margin-top:6px}
.wc .f u{color:#191512}.wc .f .us{margin-left:0;background:#eeece0;border-radius:6px;padding:1px 6px;color:#191512}
.chip{display:inline-block;background:#f0eee3;border-radius:7px;padding:3px 8px;font:500 10.8px/14px Inter,sans-serif;margin:0 4px 6px 0}
.chip.on{background:#3a3633;color:#fff}.chip i{font-style:normal;color:#77736a;margin-left:4px}.chip.on i{color:#cfcac2}
.cur{position:absolute;pointer-events:none;animation:curm 7s ease-in-out infinite;z-index:5}
.cur span{display:inline-block;color:#fff;border-radius:99px;padding:3px 10px;font:500 13px/18px Inter,sans-serif;margin-left:12px;margin-top:10px}
@keyframes curm{0%,100%{transform:translate(0,0)}30%{transform:translate(22px,-9px)}60%{transform:translate(-14px,6px)}}
.feed{position:absolute;right:52px;top:650px;text-align:right;font:500 12.5px/18px Inter,sans-serif;color:#191512}
.feed div{white-space:nowrap}.feed i{font-style:normal;color:#6f6b61}
.stats{position:absolute;left:1769px;top:750px;font:400 12px/14px Inter,sans-serif;color:#3d3a34}
.stats u{font-weight:500;color:#191512}
.btabs{position:absolute;left:0;bottom:0;width:2000px;height:38px;background:#fff;border-top:1px solid #dcdad2;display:flex}
.btabs button{border:0;border-right:1px solid #dcdad2;background:#fff;padding:0 17px;font:500 14px/38px Inter,sans-serif;color:#191512;cursor:pointer}
.btabs button:hover{background:#f6f5ee}
.ricon{position:absolute;z-index:6;border:0;background:none;padding:0;cursor:pointer;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.ricon:hover{transform:scale(1.12) rotate(-6deg)}
.ricon:focus-visible{outline:2px solid #191512;outline-offset:2px;border-radius:8px}
.face{animation:fbob 3.8s ease-in-out infinite}
.face svg,.ricon svg{display:block;overflow:visible}
@keyframes fbob{0%,100%{translate:0 0;rotate:-3deg}50%{translate:-2px -3px;rotate:3deg}}
.av{position:absolute;width:30px;height:30px;border-radius:50%;color:#fff;font:600 13px/30px Inter,sans-serif;text-align:center;box-shadow:0 0 0 2px #fffdf3;filter:url(#frough)}
.goalov{position:absolute;inset:0;z-index:20;background:rgba(236,232,188,.55);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);animation:fadein .25s ease-out}
.gpanel{position:absolute;left:620px;top:6px;width:747px;height:814px;background:#fbf4bf;border-radius:8px;box-shadow:0 20px 60px rgba(90,80,20,.18);padding:30px 36px 0 27px;overflow:auto;animation:popin .35s cubic-bezier(.2,1.3,.4,1)}
@keyframes fadein{from{opacity:0}}@keyframes popin{from{opacity:0;transform:translateY(14px) scale(.98)}}
.gpanel .lab{font:400 13px/18px "DM Mono",monospace;color:#5d5a4c}
.gpanel h2{margin:9px 0 6px;font:500 25.5px/33px Inter,sans-serif;letter-spacing:-.005em;max-width:600px}
.gmeta{font:500 13px/18px Inter,sans-serif;color:#6d6a5c;word-spacing:5px;margin-bottom:44px}
.gsec{font:500 13px/18px Inter,sans-serif;color:#6d6a5c;word-spacing:4px;margin:0 0 6px}
.gl{list-style:none;margin:0 0 28px;padding:0}
.gl li{display:flex;align-items:baseline;gap:10px;padding:7px 0 9px 13px;font:500 15px/20px Inter,sans-serif;border-radius:8px;cursor:pointer;transition:background .15s}
.gl li:hover{background:rgba(120,100,0,.06)}
.gl li:before{content:"·";color:#3c392f;width:24px;flex:none}
.gl li span{margin-left:auto;font:500 12.5px/18px Inter,sans-serif;color:#6d6a5c;white-space:nowrap}
.gl li.dn{color:#9b977f;text-decoration:line-through}
.gl li.dn:before{content:"✓"}
.esc{position:absolute;right:20px;top:22px;border:0;border-radius:99px;background:#f2efd8;padding:4px 11px;font:500 12px/16px Inter,sans-serif;cursor:pointer}
.esc:hover{background:#e7e3c5}
.gpanel .gx{position:sticky;top:0}
@media (prefers-reduced-motion:reduce){.face,.cur{animation:none!important}}
'''
  # ---------- flower-textured icon defs
  DEFS='''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<radialGradient id="fpet" cx=".38" cy=".32" r=".85"><stop offset="0" stop-color="#ffe9f2"/><stop offset=".35" stop-color="#fbb4d0"/><stop offset=".72" stop-color="#ee6fa2"/><stop offset="1" stop-color="#c22f6c"/></radialGradient>
<linearGradient id="fstk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0f6"/><stop offset=".45" stop-color="#fcc6dc"/><stop offset="1" stop-color="#ef86b1"/></linearGradient>
<linearGradient id="fline" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f27fae"/><stop offset=".6" stop-color="#d63c7c"/><stop offset="1" stop-color="#a3124f"/></linearGradient>
<radialGradient id="fgold" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffe680"/><stop offset=".55" stop-color="#f2b21c"/><stop offset="1" stop-color="#8a4c04"/></radialGradient>
<filter id="fvein" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="1.8 .22" numOctaves="2" seed="4" result="n"/><feColorMatrix in="n" values="0 0 0 0 1  0 0 0 0 .92  0 0 0 0 .96  0 0 0 .38 -.12" result="v"/><feComposite in="v" in2="SourceGraphic" operator="in" result="vv"/>
<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9" result="g"/><feColorMatrix in="g" values="0 0 0 0 .45 0 0 0 0 .02 0 0 0 0 .18 0 0 0 .22 -.08" result="gg"/><feComposite in="gg" in2="SourceGraphic" operator="in" result="g2"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="vv"/><feMergeNode in="g2"/></feMerge></filter>
<filter id="fsh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="1.6" stdDeviation="1.3" flood-color="#3a2a20" flood-opacity=".22"/></filter>
<filter id="fgloss" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceAlpha" stdDeviation="1"/><feSpecularLighting surfaceScale="2.4" specularConstant=".7" specularExponent="18" lighting-color="#fff"><feDistantLight azimuth="235" elevation="50"/></feSpecularLighting><feComposite in2="SourceAlpha" operator="in" result="s"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="s"/></feMerge></filter>
<filter id="frough" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="2" seed="11" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="1.3" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation=".18"/></filter>
<filter id="frough2" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="3" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="2" xChannelSelector="R" yChannelSelector="G"/></filter>
</defs></svg>'''
  INK='#141110'
  def eyes(kind):
    out=[]
    for cx in (19,37):
      if kind=='ring':
        out.append(f'<circle cx="{cx}" cy="17" r="7.2" fill="none" stroke="{INK}" stroke-width="1.5"/><circle cx="{cx}" cy="17" r="5" fill="{INK}"/><circle cx="{cx-1.6}" cy="15.2" r="1.1" fill="#fff"/>')
      elif kind in('soft','mid'):
        r=5 if kind=='soft' else 5.8
        out.append(f'<circle cx="{cx}" cy="17.5" r="{r}" fill="{INK}"/><circle cx="{cx-r*.38:.2f}" cy="{17.5-r*.38:.2f}" r="{r*.36:.2f}" fill="#fff"/>')
      elif kind=='solid':
        out.append(f'<circle cx="{cx}" cy="17" r="7" fill="{INK}"/>')
      elif kind=='dia':
        out.append(f'<path d="M{cx} 10.5 L{cx+6} 17 L{cx} 23.5 L{cx-6} 17Z" fill="{INK}"/>')
    if kind=='soft':
      out.append(f'<circle cx="11" cy="23.5" r="1.4" fill="none" stroke="{INK}" stroke-width=".9"/><circle cx="45" cy="23.5" r="1.4" fill="none" stroke="{INK}" stroke-width=".9"/>')
    return ''.join(out)
  def face(kind,dot=True):
    par=f'<path d="M8.5 6 Q2.5 17 8.5 28 M47.5 6 Q53.5 17 47.5 28" fill="none" stroke-linecap="round" stroke-width="{3.6 if kind=="solid" else 3}"/>'
    mouth='<path d="M24 24.5 Q28 28.5 32 24.5" fill="none" stroke-linecap="round" stroke-width="2.4"/>'
    blob=f'<g stroke="#fff" stroke-width="8.5" stroke-linejoin="round" fill="#fff">{par}{mouth}<rect x="10" y="8" width="36" height="19" rx="9"/>{"<circle cx=\'5.5\' cy=\'2.5\' r=\'2.6\'/>" if dot else ""}</g>'
    return (f'<svg width="62" height="40" viewBox="-3 -5 62 40" aria-hidden="true">'
            f'<g filter="url(#frough)"><g stroke="{INK}">{par}{mouth}</g>{eyes(kind)}'
            + (f'<circle cx="5.5" cy="2.5" r="2.4" fill="{INK}"/>' if dot else '') + '</g></svg>')
  faces=[('ring',103),('soft',146),('mid',189),('solid',232),('dia',275)]
  FACES=''.join(f'<button type="button" class="ricon" aria-label="Agent {k}" style="left:1938px;top:{y-20}px"><span class="face" style="display:block;animation-delay:-{i*0.7}s">{face(k,k!="solid" and k!="dia")}</span></button>' for i,(k,y) in enumerate(faces))
  LINE=lambda d:f'<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><g filter="url(#frough)" stroke="#55524d" stroke-width="2.3" stroke-linecap="round" fill="none">{d}</g></svg>'
  HDR=(f'<button type="button" class="ricon" aria-label="Library" style="left:1842px;top:44px">{LINE("<path d=\'M8 6v18M13 6v18M18 6l5 18\'/>")}</button>'
       f'<button type="button" class="ricon" aria-label="Stats" style="left:1879px;top:44px">{LINE("<path d=\'M8 17v7M15 8v16M22 13v11\'/>")}</button>'
       '<button type="button" class="ricon" aria-label="Profile" style="left:1912px;top:39px"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><g filter="url(#frough)">'
       '<circle cx="19" cy="21" r="14" fill="#2b201b" stroke="#141110" stroke-width="2"/>'
       '<text x="19" y="26.5" text-anchor="middle" font-family="Inter,sans-serif" font-weight="500" font-size="15" fill="#f4eee4">J</text>'
       '<circle cx="30.5" cy="9.5" r="4.2" fill="#141110" stroke="#fffdf3" stroke-width="1.6"/></g></svg></button>'
       f'<button type="button" class="ricon" aria-label="Menu" style="left:1953px;top:44px">{LINE("<path d=\'M6 11.5h18M6 18.5h18\'/>")}</button>')
  # ---------- left sidebar
  def img(k,w,h): return f'<img src="{A[k]}" width="{w}" height="{h}" alt="">'
  SIDE=(f'<button type="button" class="sb" style="left:28px;top:138px;width:96px" onClick="{{{{home}}}}" aria-label="jazz In, back to desktop">{img("jin",96,98)}jazz In</button>'
        f'<div class="sb" style="left:138px;top:140px;width:94px">{img("wiki",94,96)}wiki</div>'
        f'<div class="sb" style="left:20px;top:270px;width:106px">{img("clock",106,104)}</div>'
        f'<button type="button" class="sb" style="left:134px;top:270px;width:104px" onClick="{{{{openGoal}}}}" aria-label="Open month goal">{img("sticky",104,104)}</button>'
        '<div class="work"><b>Work</b><div><span>rounds</span><span>11</span></div><div><span>posts</span><span>30</span></div><div><span>final</span><span>1/16</span></div></div>'
        f'<div class="sb" style="left:140px;top:418px;width:82px">{img("inbox",82,88)}Inbox&nbsp; 5</div>'
        f'<div class="sb" style="left:18px;top:540px;width:98px">{img("arch",98,88)}Archives 1</div>'
        '<div class="sm ab" style="left:24px;top:878px">LinkedIn <i>· last updated 2 hours ago &nbsp;· &nbsp;83%</i></div>')
  # ---------- main columns
  W=('<div class="box" style="left:316px;top:225px;width:1700px;height:464px">'
     # card 1
     '<div class="card" style="left:4px;top:4px;width:343px;height:452px;padding:22px 24px">'
     '<div class="sm"><i>pantone post</i></div>'
     '<div style="font:500 21.5px/25px Inter,sans-serif;margin:24px 0 30px;letter-spacing:-.005em">pantone named aqua splash the colour of 2027. what do we say about it, and how does it look?</div>'
     '<div class="sm" style="font-size:10.5px;color:#6f6b61"><span style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#191512;margin-right:6px"></span>live · updated 113m ago</div>'
     '<div class="sm" style="margin-top:10px;font-size:11.5px">on track.</div><div class="sm" style="margin-top:4px;font-size:11.5px;color:#6f6b61">0 of 1 one final.</div>'
     '<div class="sm" style="margin-top:22px;font-size:11px;color:#6f6b61">rounds&nbsp; <b style="color:#191512">5</b></div><div class="sm" style="margin-top:8px;font-size:11px;color:#6f6b61">learned</div>'
     '<div style="position:absolute;left:22px;bottom:16px">'+''.join(f'<span class="chip">{c} –</span>' for c in ('writing','sources','carousel','post'))+'</div></div>'
     # writing col
     '<div class="card" style="left:352px;top:4px;width:340px;height:452px;background:#fffffb;overflow:hidden"><div class="colh">Writing<span>10 · R5</span></div>'
     '<div class="wc sel" style="top:40px"><p>Pantone named Aqua Splash the colour of 2027. Every empty pool is painted this exact pool blue.</p><p>Three things I noticed:</p><p>1. Aqua isn\'t new....</p><div class="f">1 &nbsp;History, then the pairings: New York ch… <span style="margin-left:auto">82</span><u>In the post</u></div></div>'
     '<div class="wc" style="top:172px"><p>Pantone named Aqua Splash the 2027 Color of the Year.</p><p>Every empty pool is painted this blue. Each time aqua came back, it brought a picture of the future with it. Swipe through them.</p><p style="margin:0">...</p><div class="f">2 &nbsp;Round 4: the future we liked <span style="margin-left:auto">Read&nbsp; 80</span><span class="us">Use</span></div></div>'
     '<div class="wc" style="top:305px"><p>Pantone named Aqua Splash the colour of the year.</p><p>Every empty pool is painted this blue. Each time aqua came back, it came with a promise about the future. Swipe through each one promised.</p><p style="margin:0">...</p><div class="f">3 &nbsp;Round 3: what aqua promised <span style="margin-left:auto">Read&nbsp; 79</span><span class="us">Use</span></div></div>'
     '<div class="wc" style="top:438px;color:#8a867b">Pantone named Aqua Splash the colour of 2027. Every empty</div></div>'
     # sources col
     '<div class="card" style="left:697px;top:4px;width:342px;height:452px;background:#fffffb;overflow:hidden"><div class="colh">Sources<span>11</span></div>'
     '<div style="position:absolute;left:12px;top:40px;display:grid;grid-template-columns:repeat(3,104px);gap:3px">'
     + ''.join(f'<img src="{A["s"+str(i)]}" width="104" height="98" alt="" style="display:block;border-radius:3px">' for i in range(5)) +
     '<div style="width:104px;height:98px;border-radius:3px;background:#f2efe7;padding:12px 10px"><div style="height:54px;background:#7fd0d6"></div><div style="font:700 7px/9px Inter,sans-serif;margin-top:5px">PANTONE®<br>14-4812<br><span style="font-weight:400">Aqua Splash</span></div></div></div>'
     '<div class="sm" style="position:absolute;left:12px;top:246px;font-size:10px;color:#8a867b">pictures from @openallhours.co. Swap for our own before it goes out.</div>'
     '<div class="wc" style="top:268px;left:8px;right:8px"><div class="f" style="margin:0 0 6px">Ian Bogost, The Atlantic<span style="margin-left:auto;color:#191512">Press</span><u>Open</u></div><p style="font-size:11px;line-height:16px;color:#6f6b61;margin:0">The name is completely literal. The first colour of the year, picked for a place rather than a feeling. Read past the paywall.</p></div>'
     '<div class="wc" style="top:360px;left:8px;right:8px"><div class="f" style="margin:0 0 6px"><span style="margin-left:auto;color:#191512">Press</span></div><p style="margin:0 0 4px">Aqua Sky 14-4811 in 2003, Aqua Splash 14-4812 now: one digit apart.</p><div class="f" style="margin:0">Read from a search summary.</div></div></div>'
     # carousel col
     '<div class="card" style="left:1044px;top:4px;width:342px;height:452px;background:#fffffb;overflow:hidden"><div class="colh">Carousel<span style="font-family:Inter;color:#8a867b">Colour wall</span></div>'
     '<div style="position:absolute;left:12px;top:42px;width:320px">'
     + ''.join(f'<span class="chip{" on" if n=="Colour wall" else ""}">{n}<i>{s}</i></span>' for n,s in (('Swatch cards',82),('Colour wall',81),('Quiet photo',79),('Starter pack',74),('Screensaver 2001',74),('The deep end',84))) +
     '<div class="sm" style="font-size:9.6px;line-height:13px;color:#6f6b61;margin-top:4px;display:flex;gap:10px"><span>Modelled on @databutmakeitfashion (her words: "moodboard is the BEST"): cream page, big lowercase headline, a collage, a Pantone chip.</span><u style="color:#191512;white-space:nowrap">In the post</u></div></div>'
     f'<img class="ab" src="{A["c1"]}" width="159" height="201" alt="" style="left:8px;top:125px">'
     f'<img class="ab" src="{A["c2"]}" width="163" height="201" alt="" style="left:172px;top:125px">'
     f'<img class="ab" src="{A["c3"]}" width="159" height="90" alt="" style="left:8px;top:329px">'
     f'<img class="ab" src="{A["c4"]}" width="163" height="90" alt="" style="left:172px;top:329px"></div>'
     # post col
     '<div class="card" style="left:1391px;top:4px;width:320px;height:452px;background:#fffffb;overflow:hidden"><div class="colh">Post</div>'
     '<div style="position:absolute;left:4px;top:40px;width:330px;height:420px;background:#fff;border:1.5px solid #ecebe1;border-radius:10px;padding:10px 12px">'
     f'<div style="display:flex;gap:10px"><img src="{A["jas"]}" width="40" height="40" alt="" style="border-radius:50%"><div style="font:400 12px/16px Inter,sans-serif;color:#6f6b61;white-space:nowrap"><span style="font-size:14px;color:#191512">Jasmine Eskan</span> · You<br>building companies, systems &amp; worlds · care<br>Scheduled · Thu 10 Dec, 8:30am · ◍</div></div>'
     '<div style="font:400 13.5px/19px Inter,sans-serif;margin:10px 0 0;white-space:nowrap">Pantone named Aqua Splash the colour of 2027.<br>Every empty pool is painted this exact pool blue.<br>…</div>'
     '<div style="font:700 30px/29px Inter,sans-serif;letter-spacing:-.025em;margin:16px 0 0 4px">pantone just handed us summer\'s color in december.</div>'
     f'<img src="{A["post"]}" width="262" height="143" alt="" style="display:block;margin:12px 0 0 6px"></div></div>'
     '</div>')
  # floating collaborator cursors
  CURS=('<div class="cur" style="left:905px;top:398px"><svg width="16" height="18" viewBox="0 0 16 18" aria-hidden="true"><path d="M1 1l13 7-6 2-3 6z" fill="#5fbf6a" stroke="#fff" stroke-width="1.2"/></svg><span style="background:#5fbf6a">(◕‿◕) Sally</span><div style="font:500 12px/16px Inter,sans-serif;color:#8a867b;margin:3px 0 0 22px">simulating again…</div></div>')
  FEED=('<div class="feed"><div style="color:#8a867b">Pantone post: writing picked, History, then the pairings: New York characters (@pathetic style)<i> · &nbsp;2h</i></div>'
        '<div>Pantone post: carousel picked, Colour wall<i> · &nbsp;2h</i></div><div>Asked Sally from search: Find me a source on colour for the Pantone post<i> · &nbsp;2h</i></div>'
        '<div style="font-weight:600">Founder sessions launch: The launch film is final<i style="font-weight:500"> · &nbsp;2h</i></div></div>'
        '<div class="stats">' + ''.join(f'<div style="margin-bottom:0"><u>{n}</u>↗ {t}</div>' for n,t in (('43','sources.'),('128','voice sessions.'),('5','extracted.'),('18','things learned this week.'),('64','outputs created.'))) +
        '<div style="margin-top:16px;font-weight:500;color:#191512;line-height:17px">(★‿★) Princess Jasmine made a new<br>rule: list every ingredient.</div><div style="margin-top:16px">Showing <b>LinkedIn</b> activity</div></div>'
        '<div class="av" style="left:1953px;top:338px;background:#141211">D<span style="position:absolute;right:-1px;bottom:-1px;width:9px;height:9px;border-radius:50%;background:#4fc36a;box-shadow:0 0 0 2px #fffdf3"></span></div>'
        '<div class="av" style="left:1953px;top:380px;background:#8b7a6c">M</div>')
  VT=('<div class="sm ab" style="left:316px;top:778px"><b style="font-weight:600">Visual templates</b><i> · Mulan · used by every series &nbsp; –</i></div>'
      '<div class="box" style="left:316px;top:798px;width:1390px;height:160px">'
      '<div class="card" style="left:4px;top:4px;width:343px;height:150px;padding:22px 24px"><div class="sm"><i>visual templates</i></div><div style="font:500 21.5px/25px Inter,sans-serif;margin-top:22px">which picture templates do our posts use?</div></div>'
      '<div class="card" style="left:352px;top:4px;width:340px;height:150px;background:#fffffb"><div class="colh">Sources<span>6 linked</span></div>'
      + ''.join(f'<div style="position:absolute;left:{8+i*110}px;top:40px;width:104px;height:110px;background:#f6f2e3;border-radius:8px;padding:28px 6px 0;text-align:center;font:500 10.5px/14px Inter,sans-serif;color:#4d493f">{t}</div>' for i,t in enumerate(('Why Micro-Graphics Became the…','<br>Armin Hofmann book','<br>Weekly moodboard'))) +
      '</div>'
      f'<div class="card" style="left:697px;top:4px;width:342px;height:150px;background:#fffffb"><div class="colh">Diagrams and moodboards<span>9 · R1</span></div><img class="ab" src="{A["diag"]}" width="332" height="67" alt="" style="left:4px;top:40px"></div>'
      f'<div class="card" style="left:1044px;top:4px;width:342px;height:150px;background:#fffffb"><div class="colh">Shortlist Simulation<span>3</span></div><img class="ab" src="{A["short"]}" width="332" height="67" alt="" style="left:4px;top:40px"></div>'
      '</div>')
  BT='<div class="btabs">'+''.join(f'<button type="button">{t}</button>' for t in ('Weekly curated drops','Weekly case','Weekly call','Weekly stories','Weekly insight','LinkedIn upgrade','Founder sessions launch','Finals','Library'))+'</div><div class="ab" style="left:868px;top:933px;width:44px;height:5px;border-radius:3px;background:#8a8880"></div>'
  import math as _m
  import json as _j
  _P=_j.load(open('logo/paths.json'))
  def FLOWER(sz,c):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" aria-hidden="true"><path fill="{c}" fill-rule="evenodd" d="{_P['fill']}"/></svg>'
  def FLOWER_O(sz):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" aria-hidden="true"><path fill="#141110" fill-rule="evenodd" d="{_P['outline']}"/></svg>'
  TOP=('<div class="mbar"><button type="button" class="homebtn" style="position:static;padding:2px" onClick="{{home}}" aria-label="Back to desktop">'+FLOWER(20,'#191512')+'</button><b>Setara</b><span>File</span><span>Edit</span><span>View</span><span>Go</span><span>Window</span><span>Seda</span><span>Help</span></div>'
       '<div class="mclock">{{clockStr}}</div>'
       '<button type="button" class="homebtn" style="left:16px;top:44px" onClick="{{home}}" aria-label="Back to desktop">'+FLOWER_O(28)+'</button><div class="ttl">Studio</div>'
       f'<div class="tabs"><img src="{A["fox"]}" width="51" height="28" alt="" style="display:block"><span style="width:1px;height:22px;background:#cfccc0;margin:0 4px"></span>'
       '<sc-for list="{{tabs}}" as="t" hint-placeholder-count="14"><button type="button" class="{{t.cls}}" onClick="{{t.pick}}">{{t.label}}</button></sc-for><span style="font:500 15.5px/28px Inter,sans-serif;color:#6f6b61;margin-left:6px">3 more</span></div>')
  GOAL_ITEMS=[('Waiting on you',[('When do founder sessions launch? No date is on record.','Founder sessions launch'),('Five decisions in Flynn’s plan wait on you.','Founder sessions launch'),('Where does it launch?','Founder sessions launch'),('Designers first, founders from 19 Jan?','Designer sessions launch'),('The sessions were drafted 2 Dec. Approve them?','Designer sessions launch'),('The workshop price is open.','Designer sessions launch'),('No profile audit is on record. Use Flynn’s order?','LinkedIn upgrade')]),
              ('Behind',[('Pick the post for Fri 4 Dec','Weekly insight · 4 Dec · 1 day late','Sally','1h 12m',3)])]
  import datetime
  ser={0:'Weekly curated drops',1:'Weekly case',2:'Weekly call',3:'Weekly stories',4:'Weekly insight'}
  prog={8:('34m',2),9:('12m',1),10:('2h 21m',5),11:('8m',1)}
  going=[];d=datetime.date(2026,12,8)
  while len(going)<16:
    if d.weekday()<5:
      tm,rn=prog.get(d.day,('',0))
      going.append((f'Pick the post for {d.strftime("%a")} {d.day} Dec',f'{ser[d.weekday()]} · {d.day} Dec','Sally',tm,rn))
    d+=datetime.timedelta(days=1)
  going+= [('Build template 2 of 3: Colour wall','Visual templates','Mulan','35m',1),('Build template 3 of 3: Quiet photo','Visual templates','Mulan','',0),('Set the weekly pattern: one series a day','Weekly pattern','Sally','15m',2),('Schedule all 16 posts','Finals · 29 Dec','Sally','',0)]
  GOAL_ITEMS.append(('Going',going))
  return CSS,DEFS,TOP,SIDE,W,CURS,FEED,VT,BT,HDR,FACES,GOAL_ITEMS
