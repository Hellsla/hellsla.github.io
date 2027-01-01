"""Edits on the booklet's two page layers: delete, move, scale and add vector objects."""
import pikepdf
from pikepdf import Name, Operator, ContentStreamInstruction as CSI, Dictionary, String, Array
from lib import *

def N(*a): return [float(round(v,5)) for v in a]
def ci(op,*operands): return CSI(list(operands),Operator(op))
def inv(m):
    a,b,c,d,e,f=m; det=a*d-b*c
    ia,ib,ic,idd=d/det,-b/det,-c/det,a/det
    return (ia,ib,ic,idd,-(e*ia+f*ic),-(e*ib+f*idd))

SX=0.99092    # the horizontal squeeze of both page layers

class Page:
    def __init__(s,pdf,n):
        s.pdf=pdf; s.n=n; s.page=pdf.pages[n-1]; s.layer={}
        r=s.page.Resources.XObject
        for L,nm in (('D','/fzFrm0'),('O','/fzFrm1')):
            fp=r[nm].Resources.XObject['/fullpage']; m=tuple(float(v) for v in r[nm].Matrix)
            ops=list(pikepdf.parse_content_stream(fp))
            objs=parse(fp,fp.Resources,m)
            for o in objs: o.layer=L
            s.layer[L]=dict(fp=fp,base=m,ops=ops,objs=objs,drop=set(),pre={},post={},add=[])
        s.objs=s.layer['D']['objs']+s.layer['O']['objs']
        f=s.layer['O']['fp'].Resources.Font
        s.fonts={'R':f['/PR0'],'B':f['/PR1']}
    # ---- queries (top-left page coordinates, points)
    def box(s,o):
        x0,y0,x1,y1=o.bbox; return (x0,H-y1,x1,H-y0)
    def find(s,x0,y0,x1,y1,kind=None,fill=None,text=None,layer=None,inside=False):
        res=[]
        for o in s.objs:
            a,b,c,d=s.box(o)
            if inside:
                if not(a>=x0 and b>=y0 and c<=x1 and d<=y1): continue
            else:
                cx,cy=(a+c)/2,(b+d)/2
                if not(x0<=cx<=x1 and y0<=cy<=y1): continue
            if kind and o.kind!=kind: continue
            if layer and o.layer!=layer: continue
            if fill and not getattr(o,'fill','').startswith(fill): continue
            if text is not None and text not in getattr(o,'text',''): continue
            if (o.layer,o.i0) in s.gone(): continue
            res.append(o)
        return res
    def gone(s): return {(L,i) for L,l in s.layer.items() for i in l['drop']}
    def text(s,needle,nth=0):
        hits=[o for o in s.objs if o.kind=='text' and needle in o.text]
        assert len(hits)>nth,(s.n,needle,[o.text for o in hits])
        return hits[nth]
    def card(s,x,y):
        """left and right edge of the smallest card around a point"""
        hit=[]
        for o in s.layer['D']['objs']:
            if o.kind!='path' or o.op!='B' or not o.fill.startswith('1.00 1.00'): continue
            a,b,c,d=s.box(o)
            if a<=x<=c and b<=y<=d and c-a>100 and d-b>40: hit.append(((c-a)*(d-b),a,c))
        assert hit,(s.n,x,y)
        _,a,c=min(hit); return a,c
    # ---- changes
    def delete(s,*objs):
        for o in objs:
            l=s.layer[o.layer]
            if o.kind=='text':
                for ins in l['ops'][o.i0+1:]:
                    op=str(ins.operator)
                    if op in('ET','Tm','Td','TD','T*','BT'): break
                    assert op not in('Tj','TJ',"'"),('following text depends on',o.text)
            l['drop'].update(range(o.i0,o.i1+1))
    def move(s,o,dx=0,dy=0,sx=1,sy=None,about=None):
        """translate (dx right, dy down) and scale about a top-left point"""
        sy=sx if sy is None else sy
        assert o.kind!='text'
        assert (o.layer,o.i0) not in s.gone(),('moved or deleted already',s.n,o.n)
        if o.layer=='D':
            s.clone(o,dx,dy,sx,sy,about,L='O'); s.delete(o); return
        l=s.layer[o.layer]
        ax,ay=about if about else (0,0); ay=H-ay
        P=(sx,0,0,sy, ax-sx*ax+dx, ay-sy*ay-dy)          # page transform
        m=mul(mul(o.ctm,P),inv(o.ctm))                     # same in the local system
        l['pre'][o.i0]=l['pre'].get(o.i0,[])+[ci('q'),ci('cm',*N(*m))]
        l['post'][o.i1]=[ci('Q')]+l['post'].get(o.i1,[])
    def add(s,ins,L='D'): s.layer[L]['add']+=ins
    def width(s,t,font,size,hr=SX):
        f=s.fonts[font]; first=int(f.FirstChar); w=list(f.Widths)
        return hr*sum(float(w[c-first]) for c in t.encode('cp1252'))*size/1000
    def write(s,x,y,t,font='R',size=10.272109,color=(0,0,0),anchor='l',L='O',hr=SX):
        L='O'      # new text always on top: nothing there can cover or clip it
        """text with its baseline at top-left coordinate y"""
        res=s.layer[L]['fp'].Resources
        name=Name('/Fk'+font)
        if name not in res.Font: res.Font[name]=s.fonts[font]
        w=s.width(t,font,size,hr)
        x-= w/2 if anchor=='c' else w if anchor=='r' else 0
        s.add([ci('q'),ci('BT'),ci('Tf',name,round(size,4)),ci('rg',*N(*color)),
               ci('Tm',*N(hr,0,0,1,x,H-y)),ci('Tj',String(t.encode('cp1252'))),ci('ET'),ci('Q')],L)
        return (x,x+w)
    def _state(s,o,color=None,stroke=None,width=None):
        three=lambda c: tuple(c)*3 if len(c)==1 else tuple(c)
        return [ci('rg',*N(*three(color or o.fc))),ci('RG',*N(*three(stroke or color or o.sc))),
                ci('w',float(width if width is not None else o.lw)),ci('J',o.cap),ci('j',o.join),
                ci('d',Array(o.dash[0]),o.dash[1])]
    def clone(s,o,dx=0,dy=0,sx=1,sy=None,about=None,color=None,stroke=None,width=None,paint=None,source=None,L=None):
        """copy a path (with its paint) to another place or layer; source = the Page it comes from"""
        src=source or s; sy=sx if sy is None else sy; L=L or o.layer
        ax,ay=about if about else (0,0); ay=H-ay
        P=(sx,0,0,sy, ax-sx*ax+dx, ay-sy*ay-dy)
        M=mul(o.ctm,P); l=src.layer[o.layer]
        if o.kind=='path':
            body=l['ops'][o.i0:o.i1+1]
            if paint: body=body[:-1]+[ci(paint)]
            s.add([ci('q'),ci('cm',*N(*M))]+s._state(o,color,stroke,width)+body+[ci('Q')],L)
        else:
            assert src is s and L==o.layer
            s.add([ci('q'),ci('cm',*N(*M))]+l['ops'][o.i0:o.i1+1]+[ci('Q')],L)
    def shift(s,o,dx=0,dy=0):
        """move a text run, keeping its own font, glyphs and matrix"""
        l=s.layer[o.layer]; a,b,c,d,e,f=mul(o.tm,o.ctm)
        show=l['ops'][o.i0]; s.delete(o)
        three=tuple(float(v) for v in o.fill.split()); three=three*3 if len(three)==1 else three
        s.add([ci('q'),ci('BT'),ci('Tf',Name(o.font),o.size),ci('rg',*N(*three)),
               ci('Tm',*N(a,b,c,d,e+dx,f-dy)),show,ci('ET'),ci('Q')],o.layer)
    def lift_text(s,o,dx=0,dy=0):
        if o.layer=='O': return s.shift(o,dx,dy)
        res=s.layer['O']['fp'].Resources.Font; name=Name('/Fd'+o.font[1:])
        res[name]=s.layer['D']['fp'].Resources.Font[o.font]
        a,b,c,d,e,f=mul(o.tm,o.ctm); show=s.layer['D']['ops'][o.i0]; s.delete(o)
        three=tuple(float(v) for v in o.fill.split()); three=three*3 if len(three)==1 else three
        s.add([ci('q'),ci('BT'),ci('Tf',name,o.size),ci('rg',*N(*three)),
               ci('Tm',*N(a,b,c,d,e+dx,f-dy)),show,ci('ET'),ci('Q')],'O')
    def lift(s,*objs,dx=0,dy=0):
        """move objects on top of the text layer (nothing there can cover them)"""
        for o in objs:
            if o.kind=='text':
                s.lift_text(o,dx,dy)
            else:
                assert o.kind=='path'
                s.clone(o,dx=dx,dy=dy,L='O'); s.delete(o)
    # ---- drawing in page coordinates
    def _path(s,pts,close):
        out=[]
        for k,p in enumerate(pts):
            if len(p)==2: out.append(ci('m' if k==0 else 'l',*N(p[0],H-p[1])))
            else: out.append(ci('c',*N(p[0],H-p[1],p[2],H-p[3],p[4],H-p[5])))
        if close: out.append(ci('h'))
        return out
    def poly(s,pts,fill=None,stroke=None,w=1,dash=None,cap=1,L='D'):
        out=[ci('q'),ci('J',cap),ci('j',1),ci('w',float(w))]
        if dash: out.append(ci('d',Array([float(v) for v in dash]),0))
        else: out.append(ci('d',Array([]),0))
        if fill: out.append(ci('rg',*N(*fill)))
        if stroke: out.append(ci('RG',*N(*stroke)))
        out+=s._path(pts,bool(fill))
        out+=[ci('B' if fill and stroke else 'f' if fill else 'S'),ci('Q')]
        s.add(out,L)
    def rrect(s,x0,y0,x1,y1,r,**kw):
        k=r*0.4477
        s.poly([(x0+r,y0),(x1-r,y0),(x1-k,y0,x1,y0+k,x1,y0+r),(x1,y1-r),(x1,y1-k,x1-k,y1,x1-r,y1),
                (x0+r,y1),(x0+k,y1,x0,y1-k,x0,y1-r),(x0,y0+r),(x0,y0+k,x0+k,y0,x0+r,y0)],**kw)
    def circle(s,cx,cy,r,**kw):
        k=r*0.5523
        s.poly([(cx+r,cy),(cx+r,cy+k,cx+k,cy+r,cx,cy+r),(cx-k,cy+r,cx-r,cy+k,cx-r,cy),
                (cx-r,cy-k,cx-k,cy-r,cx,cy-r),(cx+k,cy-r,cx+r,cy-k,cx+r,cy)],**kw)
    # ---- a text line with inline formulas
    def line(s,base,x0,x1,parts=None,center=None,gaps=None,up=9.5,down=3.5,join=3.0,maxw=None,dy=0,verbose=False):
        """set the items of one line again with proper spaces; base = baseline, x0..x1 = the card"""
        x0,x1=s.card((x0+x1)/2,base-3)
        texts=[o for o in s.find(x0,0,x1,H,kind='text') if abs((H-o.base[1])-base)<1.2]
        glyphs=[o for o in s.objs if o.kind!='text' and (o.layer,o.i0) not in s.gone()
                and x0<=(o.bbox[0]+o.bbox[2])/2<=x1 and base-up<=H-(o.bbox[1]+o.bbox[3])/2<=base+down
                and o.bbox[3]-o.bbox[1]<14 and o.bbox[2]-o.bbox[0]<60
                and not getattr(o,'fill','').startswith('1.00 1.00')]
        units=[]
        for o in sorted(texts+glyphs,key=lambda o:o.bbox[0]+(3 if o.kind=='text' else 0)):
            if o.kind!='text' and units and units[-1][0]=='F' and o.bbox[0]-units[-1][3]<join:
                units[-1][1].append(o); units[-1][3]=max(units[-1][3],o.bbox[2]); continue
            if o.kind=='text': units.append(['T',[o],o.bbox[0],o.bbox[0]+o.wid])
            else: units.append(['F',[o],o.bbox[0],o.bbox[2]])
        sp=0.2261*10.18*(texts[0].hr/SX if texts else 1)
        g=[]
        for a,b in zip(units,units[1:]):
            t=b[1][0].text if b[0]=='T' else ''
            g.append((0.35 if t[:1] in '.,' else 0) if t[:1] in '.,-\u2013:' and t else sp)
        if gaps: 
            for k,v in gaps.items(): g[k]=v
        widths=[u[3]-u[2] for u in units]
        total=sum(widths)+sum(g)
        c=center if center is not None else (x0+x1)/2
        x=c-total/2
        assert total<=(maxw or x1-x0-3),('line too wide',s.n,base,total,x1-x0)
        if verbose: print(s.n,base,[(u[0],u[1][0].text if u[0]=='T' else len(u[1]),round(u[2],1)) for u in units],'->',round(x,1),round(x+total,1))
        for k,u in enumerate(units):
            dx=x-u[2]
            for o in u[1]:
                if o.kind=='text': s.lift_text(o,dx,dy)
                else: s.move(o,dx=dx,dy=dy)
            x+=widths[k]+(g[k] if k<len(g) else 0)
        return units
    def save(s):
        for L,l in s.layer.items():
            if not(l['drop'] or l['pre'] or l['add']): continue
            out=[]
            for i,ins in enumerate(l['ops']):
                out+=l['pre'].get(i,[])
                if i not in l['drop']: out.append(ins)
                out+=l['post'].get(i,[])
            if l['add']: out=[ci('q')]+out+[ci('Q'),ci('q'),ci('cm',*N(*inv(l['base'])))]+l['add']+[ci('Q')]
            l['fp'].write(pikepdf.unparse_content_stream(out))
