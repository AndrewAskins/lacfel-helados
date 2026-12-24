import re,base64,random,math,sys
S='dibujos/'
use='pay cacao oaxaca jacaranda ninos tenate vainilla queso fresa cono copa vaca cantaro leche pareja'.split()
dim={};syms=''
for n in use:
    s=open(S+n+'.svg').read();w,h=re.search(r'width="(\d+)" height="(\d+)"',s).groups();dim[n]=(int(w),int(h))
    d=re.findall(r'<path d="([^"]+)"[^>]*?(?:transform="translate\(([^)]*)\)")?[^>]*/?>',s)
    body=''.join(re.sub(r' fill="#[0-9a-fA-F]+"','',p) for p in re.findall(r'<path[^>]*/?>',s))
    syms+=f'<symbol id="d-{n}" viewBox="0 0 {w} {h}">{body}</symbol>\n'
# corner ornament, drawn after the shop tiles, with a little hand wobble
random.seed(5)
j=lambda v,a=.7:round(v+random.uniform(-a,a),1)
def poly(p,a=.6):return 'M'+'L'.join(f'{j(x,a)} {j(y,a)}' for x,y in p)+'Z'
P=[]
for a,b in ((5,10),(15,26),(31,36),(42,47)):
    for fl in (0,1):
        r=[(a,4),(b,4),(b,8.5),(a,8.5)];P.append(poly([(y,x) if fl else (x,y) for x,y in r],.5))
for fl in (0,1):
    t=[(62,3.5),(84,3.5),(84,6.5),(62,6.5)];P.append(poly([(y,x) if fl else (x,y) for x,y in t],.4))
    t=[(67,10),(79,10),(73,18)];P.append(poly([(y,x) if fl else (x,y) for x,y in t],.5))
R1,R2=50,54.5
pts=[(R2*math.cos(t),R2*math.sin(t)) for t in [math.radians(x) for x in range(19,72,6)]]+[(R1*math.cos(t),R1*math.sin(t)) for t in [math.radians(x) for x in range(71,18,-6)]]
P.append(poly(pts,.35))
def dot(x,y,r):return poly([(x+r*math.cos(t*math.pi/4),y+r*math.sin(t*math.pi/4)) for t in range(8)],.25)
for x,y in ((51.5,14),(14,51.5)):P.append(dot(x,y,3.1))
for x,y in ((59,20),(20,59)):P.append(dot(x,y,1.8))
c=23
for q in range(4):
    t=q*math.pi/2+math.pi/4;u=t+math.pi/2;ax,ay=math.cos(t),math.sin(t);bx,by=math.cos(u),math.sin(u)
    P.append(poly([(c+ax*3.4,c+ay*3.4),(c+ax*7+bx*3.4,c+ay*7+by*3.4),(c+ax*11.5,c+ay*11.5),(c+ax*7-bx*3.4,c+ay*7-by*3.4)],.4))
P.append(dot(c,c,1.7));P.append(dot(37,37,2.2))
syms+='<symbol id="esq" viewBox="0 0 100 100"><path d="'+''.join(P)+'"/></symbol>'
def dr(n,c='',alt=''):
    w,h=dim[n];a=f'role="img" aria-label="{alt}"' if alt else 'aria-hidden="true"'
    return f'<svg class="d {c}" viewBox="0 0 {w} {h}" {a}><use href="#d-{n}"/></svg>'
bolar=re.search(r'<path.*/>',open('dibujos/bola-relleno.svg').read())[0].replace('fill="#E9B3AC"','class="bola"')
esq=''.join(f'<svg class="esq e{i}" viewBox="0 0 100 100" aria-hidden="true"><use href="#esq"/></svg>' for i in range(4))
def base(n):return '<div class="base" aria-hidden="true">'+''.join(f'<i style="opacity:{random.choice([0,0,.25,.5,.8,1])}"></i>' for _ in range(n))+'</div>'
t=open('template.html').read()
t=re.sub(r'\{\{dr (\w+)(?: ([\w-]+))?(?: "([^"]*)")?\}\}',lambda m:dr(m[1],m[2] or '',m[3] or ''),t)
t=re.sub(r'\{\{base (\d+)\}\}',lambda m:base(int(m[1])),t)
t=t.replace('{{cono-sabores}}','<svg class="d" viewBox="0 0 623 1199" aria-hidden="true">'+bolar+'<use href="#d-cono"/></svg>').replace('{{esq}}',esq).replace('{{syms}}',syms)
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
for n in ('lato400',):t=t.replace('{{'+n+'}}',b(n+'.woff2'))
t=t.replace('{{font}}',b('geist.woff2')).replace('{{pie}}',open('bici/pie.html').read()).replace('{{bici}}',open('bici/bici.html').read())
assert '{{' not in t,re.findall(r'\{\{.{0,30}',t)
open('index.html','w').write(t);print(len(t)//1024,'KB')

# the public site: same page, plus icon, share card and address
import os,re as _r
SITIO='https://lacfelhelados.mx/'
os.makedirs('sitio',exist_ok=True)
p=_r.sub(r'@font-face\{font-family:Geist;[^}]*\}\n','',t).replace('Lato,Geist,','Lato,')
titulo=_r.search(r'<title>(.*?)</title>',p)[1];desc=_r.search(r'name="description" content="([^"]*)"',p)[1]
p=p.replace('<style>',f'''<link rel="canonical" href="{SITIO}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#FAF7EF">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_MX">
<meta property="og:url" content="{SITIO}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITIO}compartir.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Lacfel, helado artesanal, entre dibujos azules de un pay, cacao, queso, vainilla y dos niños con globos">
<meta name="twitter:card" content="summary_large_image">
<style>''',1)
assert 'Geist' not in p
open('sitio/index.html','w').write(p);print('sitio',len(p)//1024,'KB')
cono=open('dibujos/cono.svg').read();c=''.join(_r.sub(r' fill="#[0-9a-fA-F]+"','',x) for x in _r.findall(r'<path[^>]*/?>',cono))
bola=_r.search(r'<path.*/>',open('dibujos/bola-relleno.svg').read())[0]
open('sitio/favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 1400"><rect width="1400" height="1400" rx="260" fill="#FAF7EF"/><g transform="translate(388 100)">{bola}<g fill="#2A4696" stroke="#2A4696" stroke-width="10">{c}</g></g></svg>')
