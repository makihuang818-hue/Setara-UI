from PIL import Image
import numpy as np
from collections import Counter
def binary_dilation(m):
  p=np.pad(m,1); return m|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
def binary_fill_holes(m):
  out=np.pad(~m,1,constant_values=True); reach=np.zeros_like(out); reach[0,:]=reach[-1,:]=reach[:,0]=reach[:,-1]=True; reach&=out
  while True:
    n=binary_dilation(reach)&out
    if (n==reach).all(): break
    reach=n
  return ~reach[1:-1,1:-1]
m=Image.open('mixv6.png').convert('RGBA'); C=220
def doit(i,R=36,thr=60,box=72,post=6,sh=1,lum=False):
  cell=Image.fromarray(np.array(m.crop((i*C,0,(i+1)*C,C))))
  a=np.array(cell).astype(int)
  op=a[a[...,3]>250][:,:3]; tc=np.array(Counter(map(tuple,op)).most_common(1)[0][0])
  # pixelate the inner box region only
  x0=110-box; y0=100-box; S=2*box
  reg=cell.crop((x0,y0,x0+S,y0+S)).resize((R,R),Image.BOX)
  r=np.array(reg).astype(float)
  d=np.sqrt(((r[...,:3]-tc)**2).sum(-1)); mk=(d>thr)&(r[...,3]>250)
  if lum:
    L=r[...,:3]@[.3,.59,.11]; Lt=tc@[.3,.59,.11]; mk=((L>Lt+6)|(L<Lt-45))&(r[...,3]>250)
  filled=binary_fill_holes(mk)
  edge=binary_dilation(filled)&~filled
  body=filled|edge; shd=np.zeros_like(body)
  if sh: shd[sh:,sh:]=body[:-sh,:-sh]; shd&=~body
  rgb=r[...,:3]
  if post: rgb=np.round(rgb/255*post)*(255/post)
  o=np.zeros((R,R,4),np.uint8)
  o[filled,:3]=rgb[filled] if lum else np.where(mk[filled][:,None],rgb[filled],tc); o[filled,3]=255
  o[edge]=(20,18,18,255); o[shd]=(20,18,18,255)
  big=Image.fromarray(o).resize((S,S),Image.NEAREST)
  # clean tile: replace object pixels with tile colour
  full_d=np.sqrt(((a[...,:3]-tc)**2).sum(-1))
  yy,xx=np.mgrid[0:C,0:C]; inner=(abs(xx-110)<box)&(abs(yy-100)<box)
  base=a.copy(); base[(full_d>thr*0.6)&(a[...,3]>250)&inner,:3]=tc
  t=Image.fromarray(base.astype(np.uint8)); t.alpha_composite(big,(x0,y0))
  return t
out=m.copy()
for i,kw in ((4,dict(R=34,thr=60,sh=0)),(13,dict(R=30,thr=60)),(6,dict(R=38,thr=22,box=76,post=0,lum=True))):
  out.paste(doit(i,**kw),(i*C,0))
b=Image.open('mixv8.png'); b.paste(out.crop((4*C,0,5*C,C)),(4*C,0)); b.save('mixv9.png')
im=Image.new('RGBA',(660,220),(240,200,220,255))
for k,i in enumerate((4,13,6)): im.alpha_composite(out.crop((i*C,0,(i+1)*C,C)),(k*220,0))
im.save('pxcheck.png')
