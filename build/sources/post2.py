s=open('gen2.py').read()
s=s.replace("open('root/project/Main.dc.html','w').write(html)","""html=html.replace('STUDIOCSS',open('studio_css.txt').read()+'.hidden{display:none}.gl li .gt{font-weight:500;flex:1 1 auto;text-align:left}').replace('STUDIOHTML',open('studio_html.txt').read()).replace('STUDIOJS',open('js.txt').read().replace('GOALITEMS',open('studio_items.json').read()))
open('root/project/Main.dc.html','w').write(html)""")
s=s.replace('onClick="{{{{openStudio}}}}"','onClick="{{openStudio}}"')
s=s.replace('f81e8feb417d6233482b5429cdcd56aa','6e4b942ea17070d16118d75c77127353')
old="""{'<span class="firefx"></span>' if i==3 else ''}"""
assert old in s
spk=''.join(f'<span class="spk" style="left:{x}px;top:{y}px;width:{w}px;height:{w}px;animation-delay:{dl}s"></span>' for x,y,w,dl in ((25,25,11,0),(71,30,9,-.7),(68,68,12,-1.3),(28,64,8,-1.9),(50,22,7,-.4)))
s=s.replace(old,"""{'<span class="firefx"></span>' if i==3 else (EXTRA8 if i==8 else ('<span class="lcfx"></span>' if i==14 else ({6:'<span class="stm"><i></i><i></i><i></i></span>',2:'<span class="cfx cfx-set"></span>',12:'<span class="cfx cfx-drg"></span>'}.get(i,''))))}""")
s=s.replace("apps=[]","apps=[]\nEXTRA8='<span class=\"shine\"></span>"+spk.replace('"','\\"')+"'",1)
css=(".spk{{position:absolute;pointer-events:none;background:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 7 7' shape-rendering='crispEdges'%3E%3Cpath fill='%23fff' d='M3 0h1v2h1v1h2v1H5v1H4v2H3V5H2V4H0V3h2V2h1z'/%3E%3Cpath fill='%2397f4ff' d='M3 3h1v1H3z'/%3E%3C/svg%3E\") center/100% 100% no-repeat;transform:scale(0);animation:spk 2.2s ease-in-out infinite;filter:drop-shadow(0 0 3px rgba(150,240,255,.9))}}"
     "@keyframes spk{{0%,55%,100%{{transform:scale(0) rotate(0)}}70%{{transform:scale(1) rotate(45deg)}}82%{{transform:scale(.55) rotate(90deg)}}}}"
     ".shine{{position:absolute;left:20px;top:20px;width:64px;height:64px;border-radius:15px;overflow:hidden;pointer-events:none;background:linear-gradient(115deg,transparent 35%,rgba(190,250,255,.35) 47%,rgba(255,255,255,.55) 50%,rgba(190,250,255,.35) 53%,transparent 65%) no-repeat;background-size:300% 100%;animation:shn 3.4s ease-in-out infinite;mix-blend-mode:screen}}"
     "@keyframes shn{{0%,40%{{background-position:120% 0}}75%,100%{{background-position:-20% 0}}}}"
     ".lcfx{{position:absolute;left:20px;top:20px;width:64px;height:64px;border-radius:15px;background:url(/_blob/8b7cab5de329620d5151b5e3db6497ec) center/100% 100% no-repeat;pointer-events:none}}"
     ".cfx{{position:absolute;left:0;top:0;width:110px;height:110px;background:center/110px 110px no-repeat;pointer-events:none;image-rendering:pixelated}}.cfx-set{{background-image:url(/_blob/b46d4d89b373c565c0ab92378e6c3909)}}.cfx-drg{{background-image:url(/_blob/fc3e893213d9819eb5d8d5839a91a009)}}"
     ".stm{{position:absolute;left:34px;top:6px;width:38px;height:52px;pointer-events:none;z-index:2}}.stm i{{position:absolute;bottom:0;width:11px;height:30px;border-radius:50%;border-left:4.5px solid rgba(255,255,255,.95);filter:blur(1.4px) drop-shadow(0 0 3px rgba(120,90,70,.35));opacity:0;animation:stm 3.2s ease-in-out infinite}}.stm i:nth-child(1){{left:4px}}.stm i:nth-child(2){{left:13px;animation-delay:-1.07s;height:34px}}.stm i:nth-child(3){{left:22px;animation-delay:-2.13s}}@keyframes stm{{0%{{transform:translateY(8px) scaleX(1) skewX(0);opacity:0}}25%{{opacity:.85}}50%{{transform:translateY(-6px) scaleX(-1) skewX(12deg)}}80%{{opacity:.35}}100%{{transform:translateY(-14px) scaleX(1) skewX(-10deg);opacity:0}}}}@media (prefers-reduced-motion:reduce){{.stm i{{animation:none;opacity:.5}}}}"
     ".mixw{{display:none}}")
s=s.replace(".mixw{{display:none}}",css,1)
open('gen2.py','w').write(s)
s=open('gen2.py').read()
s=s.replace('<div class="s-mix v2 {{{{scrCls}}}}" style="width: 2000px; height: 1003px;','<div class="s-mix v2 {{{{scrCls}}}} {{{{panCls}}}}" style="width: 2000px; height: 1003px;',1)
s=s.replace('overflow: hidden; position: relative">\n<div class="stage"','overflow: hidden; position: relative">\n<div class="zclip"><div class="zw" style="transform: {{{{zoomT}}}}">\n<div class="stage"',1)
s=s.replace("\nSTUDIOHTML\n</div>\n</x-dc>","\nSTUDIOHTML\n</div></div>\nZOOMCTL\n</div>\n</x-dc>",1)
s=s.replace("window.addEventListener('keydown', this.onKey); }}","window.addEventListener('keydown', this.onKey);\nZOOMMOUNT  }}",1)
s=s.replace("window.removeEventListener('keydown', this.onKey); }}","window.removeEventListener('keydown', this.onKey);\nZOOMUNMOUNT  }}",1)
s=s.replace("STUDIOJS","ZOOMVALS\nSTUDIOJS",1)
s=s.replace("open('root/project/Main.dc.html','w').write(html)","""for k,f in (('ZOOMCTL','zoom_ctl.html'),('ZOOMMOUNT','zoom_mount.js'),('ZOOMUNMOUNT','zoom_unmount.js'),('ZOOMVALS','zoom_vals.js')): html=html.replace(k,open(f).read())
html=html.replace('.hidden{display:none}','.hidden{display:none}'+open('zoom.css').read()+open('goal2.css').read())
open('root/project/Main.dc.html','w').write(html)""")
open('gen2.py','w').write(s)
