"""Piirsi FY14:n kuvatiedostot (pinch, icf, big-machines hero) kansioon sivulle/. Vaatii Playwrightin ja Pillow:n."""
import sys, math, pathlib, io
HERE=pathlib.Path(__file__).resolve().parent
from playwright.sync_api import sync_playwright
from PIL import Image
O=HERE/'sivulle'; O.mkdir(exist_ok=True)
VIO,GRN,RED,PINK,PINKE,OUT='#5f2be0','#178a1e','#d4181c','#fdbfd8','#e02a78','#17202c'
def arrow(x0,y0,x1,y1,c,w,h):
    L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; bx,by=x1-ux*h,y1-uy*h; k=h*.42
    return (f'<line x1="{x0}" y1="{y0}" x2="{bx+ux}" y2="{by+uy}" stroke="{c}" stroke-width="{w}"/>'
            f'<polygon points="{x1},{y1} {bx-uy*k},{by+ux*k} {bx+uy*k},{by-ux*k}" fill="{c}"/>')
def rr(x,y,w,h,r,fill,edge,ew,out=1.4):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{OUT}" stroke-width="{ew+2*out}"/>' if out else '')+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="{ew}"/>'
def pinch():
    s=[]; y=110
    s.append(rr(70,y-28,460,56,28,PINK,PINKE,2.2)); s.append(arrow(110,y,500,y,VIO,4.6,17))
    for x in range(100,520,70):
        for yy,o in ((y-52,1),(y+52,0)):
            s.append(f'<circle cx="{x}" cy="{yy}" r="9" fill="none" stroke="{GRN}" stroke-width="2.3"/>')
            s.append(f'<circle cx="{x}" cy="{yy}" r="2.7" fill="{GRN}"/>' if o else f'<path d="M{x-6.2},{yy-6.2} l12.4,12.4 M{x+6.2},{yy-6.2} l-12.4,12.4" stroke="{GRN}" stroke-width="2.3"/>')
    for x in (135,275,415): s+= [arrow(x,y-82,x,y-31,RED,4.6,15),arrow(x,y+82,x,y+31,RED,4.6,15)]
    y=310; xs=[92+46*k for k in range(10)]
    # takimmaiset puolikkaat putken takana, etummaiset edessä
    for x in xs: s.append(f'<path d="M{x},{y-56} A9,56 0 0 1 {x},{y+56}" fill="none" stroke="#b9a4f3" stroke-width="5"/>')
    s.append(f'<g opacity=".88">{rr(60,y-44,480,88,44,"#e8f3fc","#71838f",3)}</g>')
    s.append(rr(100,y-18,400,36,18,PINK,PINKE,2.2,0))
    s.append(arrow(180,y,420,y,GRN,4.6,16))
    for x in xs: s.append(f'<path d="M{x},{y-56} A9,56 0 0 0 {x},{y+56}" fill="none" stroke="{VIO}" stroke-width="5" stroke-linecap="round"/>')
    for x in (xs[2],xs[5],xs[8]):                      # virran suunta etupuolella: alas, B oikealle
        s.append(f'<polygon points="{x-5.6},{y+43} {x-17},{y+19} {x+2.6},{y+20.5}" fill="{VIO}"/>')
    for x in (207,345): s+=[arrow(x,y-66,x,y-21,RED,4.6,14),arrow(x,y+66,x,y+21,RED,4.6,14)]
    return '0 1.2 600 406.2',1524,1032,''.join(s)
def icf():
    s=[]; xs=[75,225,375,525]; c=145; G='#c99a06'; LAS='#0c8f3c'; OR='#e8500c'; BL='#0f6cbf'
    for x in xs[:2]:
        s.append(f'<rect x="{x-26}" y="{c-54}" width="52" height="108" fill="#fff3c4"/>')
        for d,col,w in ((0,OUT,9.6),(0,G,6)):
            for sx in (-1,1): s.append(f'<path d="M{x+sx*17},{c-56} H{x+sx*25} Q{x+sx*31},{c-56} {x+sx*31},{c-50} V{c+50} Q{x+sx*31},{c+56} {x+sx*25},{c+56} H{x+sx*17}" fill="none" stroke="{col}" stroke-width="{w}"/>')
    x=xs[0]
    for sx in (-1,1):
        for sy in (-1,1): s.append(f'<line x1="{x+sx*34}" y1="{c+sy*92}" x2="{x-sx*27}" y2="{c+sy*27.4}" stroke="{LAS}" stroke-width="3.2"/>')
    for x in xs[:2]: s.append(f'<circle cx="{x}" cy="{c}" r="12" fill="#cfe3fb" stroke="{BL}" stroke-width="2.4"/>')
    for a in range(8):
        t=2*math.pi*a/8; C,Z=math.cos(t),math.sin(t)
        s.append(f'<line x1="{xs[1]+26*C}" y1="{c+44*Z}" x2="{xs[1]+16.5*C}" y2="{c+16.5*Z}" stroke="{OR}" stroke-width="2.6"/>')
    s.append(f'<circle cx="{xs[2]}" cy="{c}" r="34" fill="#cfe3fb" stroke="{BL}" stroke-width="2.8"/>')
    for a in range(8):
        t=2*math.pi*a/8; C,Z=math.cos(t),math.sin(t)
        s.append(arrow(xs[2]+33*C,c+33*Z,xs[2]+14*C,c+14*Z,RED,3,10))
        s.append(f'<line x1="{xs[2]+39*C}" y1="{c+39*Z}" x2="{xs[2]+53*C}" y2="{c+53*Z}" stroke="#6b7480" stroke-width="2.2" stroke-dasharray="5 4"/>')
    s.append(f'<circle cx="{xs[3]}" cy="{c}" r="40" fill="#ffc88c"/><circle cx="{xs[3]}" cy="{c}" r="19" fill="#ffc88c" stroke="{OR}" stroke-width="2.6"/><circle cx="{xs[3]}" cy="{c}" r="7" fill="#fff"/>')
    return '31.1 8.1 553 284.6',1600,824,''.join(s)
def render(jobs):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        for name,(vb,w,h,body) in jobs:
            pg=b.new_page(viewport={'width':w,'height':h}); pg.set_content(f'<!DOCTYPE html><style>body{{margin:0;background:#fff}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="none">{body}</svg>')
            im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB'); im.save(O/f'{name}.webp',quality=86,method=6); print(name,im.size,(O/f'{name}.webp').stat().st_size); pg.close()
        b.close()
EL=math.radians(24); CX,CY=590,338; R0,A,KAP=232,78,1.42   # rengas: suursäde, putken säde, korkeussuhde
def P(x,y,z):                                               # y = syvyys (poispäin), z = ylös; vino yhdensuuntaisprojektio
    return CX+x, CY-z*math.cos(EL)-y*math.sin(EL), y*math.cos(EL)-z*math.sin(EL)
def tor(phi,th,a,kap=KAP,d=.28):
    r=R0+a*math.cos(th+d*math.sin(th)); return r*math.cos(phi), r*math.sin(phi), kap*a*math.sin(th)
def mix(c1,c2,t):
    f=lambda c:[int(c[i:i+2],16) for i in (1,3,5)]; return '#'+''.join(f'{round(p+(q-p)*t):02x}' for p,q in zip(f(c1),f(c2)))
def machine():
    items=[]; N,M=120,40
    for i in range(N):
        for j in range(M):
            q=[tor(2*math.pi*(i+a)/N,2*math.pi*(j+b)/M,A) for a,b in ((0,0),(1,0),(1,1),(0,1))]
            u=[q[1][k]-q[0][k] for k in range(3)]; v=[q[3][k]-q[0][k] for k in range(3)]
            nx,ny,nz=u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]; L=math.hypot(nx,ny,nz) or 1
            nx,ny,nz=nx/L,ny/L,nz/L
            if -ny*math.cos(EL)+nz*math.sin(EL)<-.02: continue
            l=max(0,.55*nz-.62*ny-.3*nx); c=mix('#5f6f80','#e6edf4',min(1,.12+l*.95))
            pp=[P(*w) for w in q]; dep=sum(w[2] for w in pp)/4
            items.append((dep,f'<polygon points="{" ".join(f"{w[0]:.1f},{w[1]:.1f}" for w in pp)}" fill="{c}" stroke="{c}" stroke-width="1"/>'))
    K,Q=16,72
    for k in range(K):
        phi=2*math.pi*(k+.5)/K
        pts=[P(*tor(phi,2*math.pi*j/Q,A+25,1.36)) for j in range(Q)]
        nf=(1-math.sin(phi))/2; col=mix('#7fb0e2','#0b67c7',nf); ed=mix('#4c7fb4','#083f80',nf)
        for off,cc,w in ((14,ed,23),(0,col,18)):
            for j in range(Q):
                a,b,c=pts[j],pts[(j+1)%Q],pts[(j+2)%Q]
                items.append(((a[2]+b[2]+c[2])/3-14+off,f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f}" fill="none" stroke="{cc}" stroke-width="{w}" stroke-linejoin="round"/>'))
    # keskipylväs
    top=P(0,0,175); bot=P(0,0,-150)
    items.append((0,f'<path d="M{CX-52},{top[1]} V{bot[1]} A52,21 0 0 0 {CX+52},{bot[1]} V{top[1]} Z" fill="url(#col)" stroke="{OUT}" stroke-width="2.5"/><ellipse cx="{CX}" cy="{top[1]}" rx="52" ry="21" fill="#c3ccd6" stroke="{OUT}" stroke-width="2.5"/>'))
    items.sort(key=lambda t:-t[0]); return ''.join(t[1] for t in items)
def person(x,y,shirt,s=.33):
    o=f'stroke="{OUT}" stroke-width="{5.5}" stroke-linejoin="round"'
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="52" ry="9" fill="#5d7387" opacity=".4"/>'
      f'<path d="M-26,0 L-24,-150 H24 L26,0 H5 L0,-100 L-5,0 Z" fill="#2b3340" {o}/><path d="M-32,-232 L-44,-140 M32,-232 L44,-140" stroke="{OUT}" stroke-width="29" stroke-linecap="round"/>'
      f'<path d="M-32,-232 L-44,-140 M32,-232 L44,-140" stroke="{shirt}" stroke-width="19" stroke-linecap="round"/><path d="M-33,-138 Q-38,-250 0,-256 Q38,-250 33,-138 Z" fill="{shirt}" {o}/>'
      f'<circle cx="-45" cy="-130" r="11" fill="#fdebd0" {o}/><circle cx="45" cy="-130" r="11" fill="#fdebd0" {o}/><circle cx="0" cy="-296" r="34" fill="#fdebd0" {o}/><path d="M-35,-298 Q-34,-336 0,-335 Q36,-336 35,-300 Q6,-314 -35,-298 Z" fill="{OUT}"/></g>')
def hero():
    s=['<defs><linearGradient id="fl" x2="0" y2="1"><stop offset="0" stop-color="#c3d3e4"/><stop offset="1" stop-color="#a9bfd6"/></linearGradient>'
       '<linearGradient id="col"><stop offset="0" stop-color="#7d8b99"/><stop offset=".4" stop-color="#dfe6ed"/><stop offset="1" stop-color="#6d7b89"/></linearGradient>'
       '<linearGradient id="wi" x2="0" y2="1"><stop offset="0" stop-color="#8fcaf6"/><stop offset="1" stop-color="#dff0fd"/></linearGradient>'
       '<linearGradient id="nb" x2="0" y2="1"><stop offset="0" stop-color="#fdf0cc"/><stop offset="1" stop-color="#f2bf68"/></linearGradient>'
       '<linearGradient id="st" x2="0" y2="1"><stop offset="0" stop-color="#8996a4"/><stop offset="1" stop-color="#5a6774"/></linearGradient></defs>',
       '<rect width="1200" height="600" fill="#f6f3ec"/>']
    for x in (0,300,600,900): s.append(f'<rect x="{x+75}" y="84" width="210" height="66" fill="url(#wi)" stroke="#aab8c6" stroke-width="3"/>'+''.join(f'<path d="M{x+75+42*k},84 v66" stroke="#eef4fa" stroke-width="3"/>' for k in range(1,5)))
    for x in (-12,288,588,888,1188): s.append(f'<rect x="{x+30}" y="40" width="26" height="410" fill="#e4e4e2"/>')
    for x in range(0,1200,100): s.append(f'<path d="M{x},38 L{x+50},4 L{x+100},38 M{x+50},0 V38" fill="none" stroke="#8a9cb0" stroke-width="7"/>')
    s.append(f'<rect y="38" width="1200" height="18" fill="url(#st)"/>')
    s.append('<rect y="430" width="1200" height="170" fill="url(#fl)"/>'+''.join(f'<path d="M{600+(x-600)*.62},430 L{600+(x-600)*1.5},600" stroke="#dbe6f1" stroke-width="2"/>' for x in range(-300,1600,130)))
    s.append(f'<rect x="395" y="58" width="390" height="26" fill="#f2590c" stroke="{OUT}" stroke-width="2.5"/><path d="M{CX},84 V122" stroke="{OUT}" stroke-width="3"/><path d="M{CX-9},122 h18 v9 a9,9 0 1 1 -14,7" fill="none" stroke="{OUT}" stroke-width="4"/>')
    # putket vasemmalle, kaappi
    s.append(f'<path d="M150,330 H320 M150,356 H320" stroke="{OUT}" stroke-width="13"/><path d="M150,330 H320 M150,356 H320" stroke="#8d9aa8" stroke-width="8"/>')
    s.append(f'<rect x="88" y="262" width="66" height="206" rx="6" fill="url(#st)" stroke="{OUT}" stroke-width="2.5"/>')
    s.append(f'<ellipse cx="{CX}" cy="500" rx="335" ry="48" fill="#6f879d" opacity=".45"/>')
    for dx,y in (): s.append(f'<rect x="{CX+dx-13}" y="{y-85}" width="26" height="85" fill="url(#st)" stroke="{OUT}" stroke-width="2"/>')
    s.append(f'<rect x="840" y="330" width="150" height="28" fill="#c3ccd6" stroke="{OUT}" stroke-width="2.5"/>')
    s.append(machine())
    # neutraalisuihku: laatikko jaloilla, putki renkaaseen
    for x in (1000,1130): s.append(f'<rect x="{x}" y="390" width="18" height="100" fill="url(#st)" stroke="{OUT}" stroke-width="2"/>')
    s.append(f'<rect x="980" y="280" width="185" height="122" rx="9" fill="url(#nb)" stroke="{OUT}" stroke-width="2.5"/>')
    for x,y,c in ((250,562,'#d92b2b'),(312,566,'#2b9142'),(690,584,'#1f74d1'),(752,580,'#f2650f'),(1068,560,'#8a35dd')): s.append(person(x,y,c))
    return '0 0 1200 600',1600,805,''.join(s)
if __name__=='__main__': render([('fy14-confinement-concepts-pinch',pinch()),('fy14-confinement-concepts-icf',icf()),('fy14-big-machines-hero',hero())])
