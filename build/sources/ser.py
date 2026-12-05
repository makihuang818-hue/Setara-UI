import re,sys
s=open(sys.argv[1]).read()
s=re.sub(r"<(path|circle|ellipse|rect|line|polyline|polygon|stop|feFlood|feComposite|feTile|feMorphology|feOffset|feMergeNode|feDropShadow|feTurbulence|feDisplacementMap|feGaussianBlur|feColorMatrix|feBlend|feFuncA|feFuncR|feFuncG|feFuncB|use|image|feDistantLight|fePointLight|feSpotLight|feImage)(\s[^<>]*?)?\s*/>",lambda m:f"<{m.group(1)}{m.group(2) or ''}></{m.group(1)}>",s)
s=re.sub(r"(\s[\w:-]+)='([^'\"]*)'",r'\1="\2"',s)
s=s.replace('Diagrams & moodboards','Diagrams &amp; moodboards')
open(sys.argv[2],'w').write(s)
