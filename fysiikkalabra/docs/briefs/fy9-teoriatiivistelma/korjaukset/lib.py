"""Content-stream model of the booklet: every painted object with its page bbox."""
import pikepdf
from pikepdf import Name, Operator, ContentStreamInstruction as CSI

def mul(a,b):  # a then b
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3],
            a[4]*b[0]+a[5]*b[2]+b[4], a[4]*b[1]+a[5]*b[3]+b[5])
def pt(m,x,y): return (m[0]*x+m[2]*y+m[4], m[1]*x+m[3]*y+m[5])
I=(1,0,0,1,0,0)
H=841.89

def font_info(f):
    if str(f.Subtype)=='/Type0':
        d=f.DescendantFonts[0]; w={}; arr=list(d.W); i=0
        while i<len(arr):
            a=int(arr[i])
            if isinstance(arr[i+1],pikepdf.Array):
                for k,v in enumerate(arr[i+1]): w[a+k]=float(v)
                i+=2
            else:
                for c in range(a,int(arr[i+1])+1): w[c]=float(arr[i+2])
                i+=3
        uni={}
        if '/ToUnicode' in f:
            import re
            s=f.ToUnicode.read_bytes().decode('latin1')
            for sec in re.findall(r'beginbfchar(.*?)endbfchar',s,re.S):
                for a,b in re.findall(r'<(\w+)>\s*<(\w+)>',sec): uni[int(a,16)]=bytes.fromhex(b).decode('utf-16-be')
            for sec in re.findall(r'beginbfrange(.*?)endbfrange',s,re.S):
                for a,b,c in re.findall(r'<(\w+)>\s*<(\w+)>\s*<(\w+)>',sec):
                    for k,g in enumerate(range(int(a,16),int(b,16)+1)): uni[g]=chr(int(c,16)+k)
        return dict(two=True,w=w,dw=float(d.get('/DW',1000)),uni=uni)
    first=int(f.get('/FirstChar',0))
    w={first+k:float(v) for k,v in enumerate(f.get('/Widths',[]))}
    return dict(two=False,w=w,dw=0,uni=None)

def decode(fi,b):
    if fi['two']:
        codes=[(b[i]<<8)|b[i+1] for i in range(0,len(b),2)]
        return codes,''.join(fi['uni'].get(c,'?') for c in codes)
    return list(b),bytes(b).decode('cp1252','replace')

class Obj:
    def __init__(s,**k): s.__dict__.update(k)
    def __repr__(s):
        x0,y0,x1,y1=s.bbox
        return f'#{s.n:<5}{s.kind:<5} x{x0:6.1f}-{x1:6.1f} y{H-y1:6.1f}-{H-y0:6.1f} {s.info}'

def parse(stream,res,base=I):
    """objects painted by one stream; bbox in PDF coordinates of the page"""
    ops=list(pikepdf.parse_content_stream(stream))
    ctm=base; stack=[]; path=[]; pstart=None; out=[]
    fill='0';strk='0';lw=1.0;dash=([],0);cap=0;join=0;fc=(0,0,0);sc=(0,0,0); tm=tlm=I; font=None;size=0;tl=0;fonts={}
    for i,ins in enumerate(ops):
        o=str(ins.operator); a=ins.operands
        f=lambda: [float(v) for v in a]
        if o=='q': stack.append((ctm,fill,strk,lw,dash,cap,join,fc,sc))
        elif o=='Q': ctm,fill,strk,lw,dash,cap,join,fc,sc=stack.pop()
        elif o=='J': cap=int(a[0])
        elif o=='j': join=int(a[0])
        elif o=='d': dash=([float(v) for v in a[0]],float(a[1]))
        elif o=='cm': ctm=mul(tuple(f()),ctm)
        elif o in('rg','g','k','sc','scn'): fill=' '.join(f'{v:.2f}' for v in f()); fc=tuple(f())
        elif o in('RG','G','K','SC','SCN'): strk=' '.join(f'{v:.2f}' for v in f()); sc=tuple(f())
        elif o=='w': lw=float(a[0])
        elif o in('m','l','c','v','y','re'):
            if pstart is None: pstart=i
            v=f()
            if o=='re': x,y,w,h=v; path+= [pt(ctm,x,y),pt(ctm,x+w,y+h),pt(ctm,x+w,y),pt(ctm,x,y+h)]
            else: path+=[pt(ctm,v[j],v[j+1]) for j in range(0,len(v),2)]
        elif o=='h': pass
        elif o in('S','s','f','F','f*','B','B*','b','b*','n'):
            if path and o!='n':
                xs=[p[0] for p in path];ys=[p[1] for p in path]
                out.append(Obj(n=pstart,kind='path',i0=pstart,i1=i,bbox=(min(xs),min(ys),max(xs),max(ys)),
                  info=f'{o} fill={fill} stroke={strk} w={lw*abs(ctm[0]):.2f} pts={len(path)}',ctm=ctm,fill=fill,strk=strk,fc=fc,sc=sc,lw=lw,dash=dash,cap=cap,join=join,op=o))
            path=[];pstart=None
        elif o=='BT': tm=tlm=I
        elif o=='Tf':
            name=str(a[0]); size=float(a[1])
            if name not in fonts: fonts[name]=font_info(res.Font[name])
            font=fonts[name]; fname=name
        elif o=='Tm': tm=tlm=tuple(f())
        elif o in('Td','TD'):
            tlm=mul((1,0,0,1,float(a[0]),float(a[1])),tlm); tm=tlm
            if o=='TD': tl=-float(a[1])
        elif o=='TL': tl=float(a[0])
        elif o=='T*': tlm=mul((1,0,0,1,0,-tl),tlm); tm=tlm
        elif o in('Tj','TJ',"'"):
            items=a[0] if o=='TJ' else [a[-1]]
            adv=0;text=''
            for it in items:
                if isinstance(it,(pikepdf.String,bytes)):
                    codes,t=decode(font,bytes(it)); text+=t
                    adv+=sum(font['w'].get(c,font['dw']) for c in codes)*size/1000
                else: adv-=float(it)*size/1000
            m=mul(tm,ctm)
            ps=[pt(m,0,-0.22*size),pt(m,adv,0.75*size),pt(m,0,0.75*size),pt(m,adv,-0.22*size)]
            xs=[p[0] for p in ps];ys=[p[1] for p in ps]
            base_pt=pt(m,0,0)
            out.append(Obj(n=i,kind='text',i0=i,i1=i,bbox=(min(xs),min(ys),max(xs),max(ys)),
               info=f'{fname} {size*abs(m[0]):.2f} base=({base_pt[0]:.1f},{H-base_pt[1]:.1f}) fill={fill} {text!r}',
               text=text,ctm=ctm,tm=tm,font=fname,size=size,adv=adv,vs=size*abs(m[3]),hr=abs(m[0]/m[3]),wid=adv*abs(m[0]),fill=fill,strk=strk,base=base_pt))
            tm=mul((1,0,0,1,adv,0),tm)
        elif o=='Do':
            x=res.XObject[str(a[0])]
            bb=[float(v) for v in x.get('/BBox',[0,0,1,1])]
            m=mul(tuple(float(v) for v in x.get('/Matrix',[1,0,0,1,0,0])),ctm)
            ps=[pt(m,bb[0],bb[1]),pt(m,bb[2],bb[3]),pt(m,bb[0],bb[3]),pt(m,bb[2],bb[1])]
            xs=[p[0] for p in ps];ys=[p[1] for p in ps]
            info=str(a[0])
            if '/Resources' in x and '/XObject' in x.Resources and '/fullpage' in x.Resources.XObject:
                fp=x.Resources.XObject['/fullpage']
                sub=parse(fp,fp.Resources,m) if '/Font' in fp.Resources else []
                info+=' TeX:'+' '.join(repr(t.text) for t in sub if t.kind=='text')
            out.append(Obj(n=i,kind='do',i0=i,i1=i,bbox=(min(xs),min(ys),max(xs),max(ys)),info=info,ctm=ctm,name=str(a[0])))
    return out

def layers(page):
    """(diagram fullpage xobject, overlay fullpage xobject)"""
    r=page.Resources.XObject
    return tuple(r[n].Resources.XObject['/fullpage'] for n in ('/fzFrm0','/fzFrm1'))
