"""Corrections A, B and C to the FY9 revision booklet (teacher's permission 2027-01-01).
usage: python fix.py [original.pdf out.pdf]
Without arguments: reads ../FY9-Teoriatiivistelma-v9.2.pdf and writes booklets/FY9-kertaus-fi.pdf. Needs pikepdf."""
import sys,os,pikepdf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import H
from edit import Page, ci, N, SX
from pikepdf import Array

here=os.path.dirname(os.path.abspath(__file__))
source,target=sys.argv[1:3] if len(sys.argv)>2 else (os.path.join(here,'..','FY9-Teoriatiivistelma-v9.2.pdf'),
    os.path.join(here,'..','..','..','..','booklets','FY9-kertaus-fi.pdf'))
pdf=pikepdf.open(source); pages={}
def P(n):
    if n not in pages: pages[n]=Page(pdf,n)
    return pages[n]

def col(o):
    c=tuple(float(v) for v in o.fill.split()); return c*3 if len(c)==1 else c
def base(o): return H-o.base[1]
def centre(o): return o.base[0]+o.wid/2

def repl(p,old,new,bases=None,center=None,size=None,anchor='c',hr=None):
    """replace whole text lines; old = needles, new = lines"""
    os_=[p.text(n) for n in old]; o=os_[0]
    c=center if center is not None else sum(map(centre,os_))/len(os_)
    bases=bases or [base(x) for x in os_]
    assert len(bases)==len(new),(old,new,bases)
    for x in os_: p.delete(x)
    for t,b in zip(new,bases):
        p.write(c,b,t,'B' if o.font=='/C1' else 'R',size or o.vs,col(o),anchor,hr=hr or o.hr)

def shift_text(p,o,dx=0,dy=0): p.lift_text(o,dx,dy)

def sel(p,x0,y0,x1,y1,kind='path',inside=True,layer='D',after=0):
    r=p.find(x0,y0,x1,y1,kind=kind,layer=layer,inside=inside)
    return [o for o in r if o.n>=after]
def at(p,n,layer='D'):
    return [o for o in p.layer[layer]['objs'] if o.n==n][0]
def span(p,a,b,layer='D'):
    return [o for o in p.layer[layer]['objs'] if a<=o.n<=b]
def mv(p,objs,dx=0,dy=0):
    for o in objs:
        if o.kind=='text': shift_text(p,o,dx,dy)
        else: p.move(o,dx=dx,dy=dy)
def scale(p,objs,s,about,sy=None):
    for o in objs: p.move(o,sx=s,sy=s if sy is None else sy,about=about)
def border(p,o):
    """draw a card's own outline once more on top"""
    p.clone(o,L='O',paint='S')
def glyph_row(p,objs,gaps,center):
    """set single glyph paths side by side again"""
    objs=sorted(objs,key=lambda o:o.bbox[0])
    w=[o.bbox[2]-o.bbox[0] for o in objs]
    x=center-(sum(w)+sum(gaps))/2
    for k,o in enumerate(objs):
        p.move(o,dx=x-o.bbox[0]); x+=w[k]+(gaps[k] if k<len(gaps) else 0)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'items.py')).read())

for p in pages.values(): p.save()
pdf.save(target,object_stream_mode=pikepdf.ObjectStreamMode.preserve,compress_streams=True,
         deterministic_id=True)
