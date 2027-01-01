# ---------- p2: sum columns and inline formulas
p=P(2)
pink=at(p,11331); p.delete(pink)
comma=at(p,36917).base[0]+p.width('12','R',10.272109)
dw=p.width('0','R',10.272109); cw=p.width(',','R',10.272109)
h0=comma+cw+dw
p.rrect(h0-0.3,386.7,h0+2*dw+0.8,424.0,3,fill=col(pink))
for needle,lead in (('12,3','12'),('+ 0,456','+ 0'),('12,756','12')):
    o=[x for x in p.objs if x.kind=='text' and x.text==needle][0]
    p.delete(o); p.write(comma-p.width(lead,'R',o.vs,o.hr),base(o),needle,'R',o.vs,col(o),hr=o.hr)
p.line(565.1,22,197)
p.line(554.6,388,564); p.line(565.9,388,564)
g=[o for o in p.find(512.5,512,519,530,kind='path',layer='D')]
assert g; mv(p,g,dx=2.4)
# ---------- p3: j=1 under the sum sign; inline formulas
p=P(3)
j=[at(p,14506),at(p,14531),at(p,14547)]
mv(p,j,dy=2.0)
p.line(495.7,205,381)
p.line(770.0,388,564); p.line(781.5,388,564)
# ---------- p4: pendulum text, inline formulas, "siirtää"
p=P(4)
fig=[o for o in p.layer['D']['objs'] if o.kind=='path' and o.n>11494 and o.bbox[2]<=110 and H-o.bbox[3]>=145 and H-o.bbox[1]<=196]
assert len(fig)>6
scale(p,fig,0.82,(86.1,146.0))
frm=[o for o in p.layer['D']['objs'] if o.kind=='path' and o.n>11494 and o.bbox[0]>=170 and H-o.bbox[3]>=145 and H-o.bbox[1]<=196]
mv(p,frm,dy=-4)
l1=p.text('Mittaa pituus ripustus'); c=centre(l1)
repl(p,['Mittaa pituus ripustus','Pienillä kulmilla'],
     [l1.text],bases=[193.0],center=c) if False else None
for x in (l1,p.text('Pienillä kulmilla')): p.delete(x)
for t,b in ((l1.text,193.0),('Kaava pätee pienillä kulmilla.',203.6),('Jaksonaika ei riipu punnuksen massasta.',214.2)):
    p.write(c,b,t,'R',l1.vs,col(l1),'c')
p.line(540.7,22,197); p.line(535.7,205,381); p.line(535.7,388,564)
# "siirtää": the broken word becomes one text run
a,b=p.text('Mikä vaikuttaa hajontaan'),p.text('rtää kaikkia tuloksia')
i=p.find(a.base[0]+a.adv*SX-1,571,b.base[0]+1,583,kind='path')
p.delete(a,b,*i)
p.write(a.base[0],base(a),'Mikä vaikuttaa hajontaan ja mikä siirtää kaikkia tuloksia?','R',a.vs,col(a),hr=a.hr)
# ---------- p5: "leveys", comparison of powers
p=P(5)
a,b=p.text('Suorakulmion le'),p.text('eys on aika')
v=p.find(137,611,150,625,kind='path')
c=(a.base[0]+b.base[0]+b.wid)/2
p.delete(a,b,*v)
p.write(c,base(a),'Suorakulmion leveys on aika ja korkeus teho.','R',a.vs,col(a),'c')
repl(p,['Vertaa tehoja'],['Vertaa tehoja samalla aikavälillä.'])
# ---------- p6: wind card gets a third text line; CO2 label
p=P(6)
water=p.find(394,145,431,165,kind='path',layer='D')
for objs,c,d in ((water,155.85,0),(span(p,2129,2192),174.15,-3),(span(p,2249,2312),192.5,-6)):
    for o in objs: p.move(o,sy=0.84,about=(412.5,c),dy=d)   # a clear gap between the three labels
for n,d in (('vesi',0),('tuuli',-3),('aurinko',-6)):
    o=[x for x in p.objs if x.kind=='text' and x.text==n and x.layer=='D' and x.n>20000][0]; shift_text(p,o,dy=d)
for n,d in (('tuuli – roottori',-3),('säteily – kenno',-6)): shift_text(p,p.text(n),dy=d)
white=at(p,361,'O'); p.move(white,sy=(192.0-144.2)/(200.0-144.2),about=(434.2,144.2))
formula=[o for o in p.find(435,204,515,222,kind='path',layer='D')]
for o in formula: p.lift(o,dy=-11.5)
l1,l2=p.text('Käytöstä syntyy'),p.text('Tuulen teho kasvaa')
c=centre(l1); p.delete(l1,l2)
p.write(c,217.6,l1.text,'R',l1.vs,col(l1),'c')
p.write(c,228.0,'Tuulen teho on verrannollinen','R',l1.vs,col(l2),'c')
p.write(c,238.4,'nopeuden kuutioon.','R',l1.vs,col(l2),'c')
p.line(635.6,296,564,join=1.0)
o=p.text('esiteollinen 280 ppm'); p.delete(o)
p.write(424.0,737.5,o.text,'R',o.vs,col(o),hr=o.hr)
# ---------- p7: inline formulas
p=P(7)
p.line(250.0,296,564)
p.line(585.6,398,564); p.line(595.7,398,564)
# ---------- p8: ideal gas sentence, theta, Q1/Q2, green section title
p=P(8)
repl(p,['Malli sopii hyvin'],['Malli toimii hyvin, kun kaasu on harvaa.'])
p.line(380.9,388,564)
p.line(650.9,22,289)
# ---------- p10 ... p13
p=P(10)
p.line(297.1,124,180,center=None) if False else None
o=p.text('suurempi'); shift_text(p,o,dx=2.4)
two=[x for x in p.objs if x.kind=='text' and x.text=='2' and abs(base(x)-302.4)<1][0]
p.delete(two); p.write(119.0,314.0,'2','R',two.vs,col(two))
p.line(513.4,388,564,dy=2.5)
formula=[o for o in p.find(405,483.5,550,496.5,kind='path',layer='D') if o.bbox[2]-o.bbox[0]<20]
assert len(formula)>4
mv(p,formula,dy=2.5)
shift_text(p,p.text('Kevyt lanka vetää'),dy=2.5)
# connected bodies: equal tension arrows, the weight of m2
cart=span(p,11124,11903); pulley=span(p,11752,11827)
T=12.5
D=6.0
p.move(at(p,11903),sx=(133.9+D-90.4)/(133.9-90.4),sy=1,about=(90.4,561.6))   # (first: the tension arrow goes on top)
for n in (11752,11827,12576,12676): p.move(at(p,n),dx=D)
th=at(p,12287); hh=at(p,12323)
p.move(th,sx=(T-5.7)/(105.3-90.4),sy=1,about=(90.4,561.6)); p.move(hh,dx=(90.4+T)-111.0)
up=-4.0
thread=at(p,11946); p.move(thread,sx=1,sy=(589.4+up-567.4)/22.0,about=(139.7,567.4),dx=D)
for o in span(p,11982,12208): p.move(o,dx=D,dy=up)
for o in span(p,12717,12870): p.move(o,dx=D,dy=up)
tv,tvh=at(p,12368),at(p,12404)
bottom=589.4+up
p.delete(tv,tvh)
red=col(tvh)
x=139.7+D
p.poly([(x,bottom),(x,bottom-T+5)],stroke=red,w=1.85,L='O')
p.poly([(x,bottom-T),(x+2.4,bottom-T+5.8),(x-2.4,bottom-T+5.8)],fill=red,L='O')
b2=607.9+up; tip=b2+14.5       # longer than T, and clear of the text under it
p.poly([(x,b2),(x,tip-5)],stroke=red,w=1.85,L='O')
p.poly([(x,tip),(x-2.4,tip-6),(x+2.4,tip-6)],fill=red,L='O')
G=at(p,10741); bar=at(p,10843)
gx,gy=144.9+D,607.6
for o in (G,bar): p.clone(o,dx=gx-G.bbox[0],dy=gy-(H-G.bbox[3]),L='O')
two=at(p,12208)
p.clone(two,dx=gx+6.5-two.bbox[0],dy=(gy+4.6)-(H-two.bbox[3]),color=red,L='O')
for n in ('Kitkaton taso ja kevyt','suuruus ja sama'):
    shift_text(p,p.text(n),dy=2.2)
# stopping distance: both bars from front to front
rf,rs,bf,bs=at(p,13830),at(p,13862),at(p,13919),at(p,13982)
front1,front2=338.7,445.2
mid=front1+(front2-front1)*(355.8-306.8)/(445.2-306.8)
y0,y1=588.2,599.5
p.delete(rf,rs,bf,bs)
for x0,x1,f,s_ in ((front1,mid,rf,rs),(mid,front2,bf,bs)):
    p.rrect(x0,y0,x1,y1,1.5,fill=col(f),stroke=s_.sc if len(s_.sc)==3 else s_.sc*3,w=1.1)
first=[at(p,n) for n in (14039,14113,14192)]
second=[at(p,n) for n in (14276,14350,14396,14447,14519,14598,14651)]
# (added after the bars, so that the formulas lie on top of them)
for o in first+second: p.lift(o) if False else None
def onto(objs,gaps,center):
    objs=sorted(objs,key=lambda o:o.bbox[0]); w=[o.bbox[2]-o.bbox[0] for o in objs]
    x=center-(sum(w)+sum(gaps))/2
    for k,o in enumerate(objs):
        p.clone(o,dx=x-o.bbox[0]); p.delete(o); x+=w[k]+(gaps[k] if k<len(gaps) else 0)
onto(first,[0.3,0.5],(front1+mid)/2)
onto(second,[0.5,0.9,0.5,0.4,0.6,0.4],(mid+front2)/2)
a,b=p.text('reaktiomatka'),p.text('jarrutusmatka')
shift_text(p,a,dx=(front1+mid)/2-centre(a)); shift_text(p,b,dx=(mid+front2)/2-centre(b))
# ---------- p11
p=P(11)
p.line(225.7,388,564); p.line(380.9,388,564); p.line(500.8,22,289)
# ---------- p13: height reference; inline 4mu^2
p=P(13)
fig=[o for o in p.layer['D']['objs'] if o.kind=='path' and 215<o.bbox[0] and o.bbox[2]<385 and H-o.bbox[3]>=143 and H-o.bbox[1]<=196 and o.n>888-1]
a,b=p.text('Korkeus mitataan'),p.text('lähellä maanpintaa')
formula=[o for o in p.find(255,196,355,211,kind='path',layer='D') if o.bbox[2]-o.bbox[0]<20]
assert len(fig)>4 and len(formula)>3
scale(p,fig,0.86,(301.0,146.0))
mv(p,formula,dy=-8.5)
c=centre(a); p.delete(a,b)
for t,y in (('Korkeus mitataan valitusta',211.6),('nollatasosta. Kaava pätee',222.2),('lähellä maanpintaa.',232.8)):
    p.write(c,y,t,'R',a.vs,col(a),'c')
p.line(775.8,296,564)
# ---------- green section titles (p8, p9)
GREEN=(0.0667,0.3294,0.251)
for n,op in ((8,126),(9,736)):
    p=P(n); pill=at(p,op,'O'); l=p.layer['O']
    hit=[i for i in range(pill.i0,pill.i1) if str(l['ops'][i].operator)=='rg']
    assert hit
    for i in hit: l['ops'][i]=ci('rg',*N(*GREEN))
# ---------- p9: the two epsilon formulas apart; wording
p=P(9)
eps=lambda a,b: [o for o in p.layer['D']['objs'] if o.kind=='path' and a<=o.n<=b]
mv(p,eps(20629,21570),dy=-1.5); mv(p,eps(21628,22727),dy=2.5)
o=p.text('Kerroin heikkenee'); c=centre(o)
p.delete(o); p.write(c,base(o),o.text.replace('heikkenee','pienenee'),'R',o.vs,col(o),'c',hr=o.hr)
# ---------- p10: the half in the work-energy formula, the momentum sentence
p=P(10)
work=[o for o in p.find(40,764.5,190,779,kind='path',layer='D') if o.bbox[2]-o.bbox[0]<20]
assert len(work)>5
mv(p,work,dy=-0.9)
for n in ('Kokonaisvoiman tekemä','kuin kappaleen liike'): shift_text(p,p.text(n),dy=1.4)
repl(p,['kappaleen. Törmäysten','säilyminen käsitellään'],
     ['kappaleen. Liikemäärän säilyminen','törmäyksissä käsitellään kartassa 12.'])
# ---------- p14: force labels clear of the planets; bottom edges
p=P(14)
f21=[o for o in p.find(123,527,142,541,kind='path',layer='D') if o.fill.startswith('0.79') or o.strk.startswith('0.79')]
assert len(f21)>=3; mv(p,f21,dx=9.5)
v1=[at(p,4924),at(p,4929),at(p,4951)]
mv(p,v1,dx=-15.0)
border(p,at(p,4275)); border(p,at(p,4816))
# ---------- p15: 1/k like the other fractions; vertex of the trajectory
p=P(15)
scale(p,[at(p,22736)],0.74,(499.15,202.55))
p.move(at(p,22868),sx=0.74,about=(499.15,202.55),dy=-1.0)   # the 1 of 1/k, off the fraction bar
p.delete(at(p,39011))
p.delete(at(p,10119),at(p,10155))   # a hidden red arrow under the blue one
mv(p,[at(p,n) for n in (39017,39026,39570,39581,39607)],dy=-3.0)
# "v_y = 0": the zero comes from the "E_p = 0" label of p13
p=P(15)
zero=at(P(13),1087); k=1.25
p.clone(zero,source=P(13),sx=k,about=(zero.bbox[0],H-zero.bbox[1]),
        dx=305.9-zero.bbox[0],dy=403.6-(H-zero.bbox[1]),L='D')
mv(p,[at(p,9886),at(p,9960),at(p,10013)],dx=-3.5,dy=-1.5)
# ---------- p16: I0 and 10 I0 above the white ground that cut them
p=P(16)
p.lift(*[at(p,n) for n in (8432,8456)],dx=1.0)
p.lift(*[at(p,n) for n in (8474,8491,8512,8536)])
# ---------- p17: pendulum bob, card corners, noise label, arcs under the title
p=P(17)
p.lift(*[at(p,n) for n in (33998,34007,34016,34028,34042)])
border(p,at(p,13445))
tick=at(p,12475); p.delete(tick)
for a,b in ((498.8,501.7),(510.4,513.3)):
    p.poly([(534.6,a),(534.6,b)],stroke=tick.sc,w=tick.lw,cap=tick.cap)
arcs=[at(p,n) for n in (14775,14819,14863,14907,14953,14999)]
scale(p,arcs,1.0,(459.7,630.5),sy=0.68)
# ---------- p18: the U of the axis inside the card
p=P(18)
mv(p,[at(p,7641)],dx=12.0)
p.line(279.8,297,564,join=3.5)
p.line(195.35,30,290); p.line(200.39,297,564); p.line(499.01,30,290)
p.move(at(p,14825),dy=-5.0)
p.poly([(331.3,233.2),(331.3,235.2)],stroke=(0.098,0.184,0.22),w=at(p,14816).lw,L='O')
mv(p,[at(p,16200)],dy=-3.0)
# ---------- p20: potential readings; charging sentence
p=P(20)
white=at(p,162,'O'); edge=H-white.bbox[3]
cut=[o for o in p.layer['D']['objs'] if o.kind=='path' and o.bbox[2]-o.bbox[0]<12 and 207<=o.bbox[0] and o.bbox[2]<=379
     and H-o.bbox[3]<edge+1 and H-o.bbox[1]>edge-0.5 and H-o.bbox[3]>edge-9]
assert len(cut)>=6
p.lift(*cut)
a,b=p.text('Varaus ja purkaus'),p.text('resistanssi tai kapasitanssi')
c=centre(a); p.delete(a,b)
for t,y in (('Varautuminen ja purkautuminen',483.4),('hidastuvat, kun resistanssi tai',493.6),('kapasitanssi kasvaa.',503.8)):
    p.write(c,y,t,'R',a.vs,col(a),'c')
tau=at(p,485,'O'); p.move(tau,dy=2.4)
# ---------- p21: Lenz, refraction lines, polarisation
p=P(21)
a,b=p.text('Virta vastustaa vuon kasvua'),p.text('N-navasta vastapäivään')
c=centre(a); p.delete(a,b)
for t,y in (('Virta vastustaa vuon kasvua.',527.6),('N-navan puolelta katsottuna virta',537.8),('kiertää vastapäivään.',548.0)):
    p.write(c,y,t,'R',a.vs,col(a),'c')
p.line(670.8,388,564,join=3.5); p.line(675.9,205,381,join=3.5)
o=p.text('Valo on poikittaista'); c=centre(o); p.delete(o)
p.write(c,base(o)-4.6,'Valo on poikittaista','B' if o.font=='/C1' else 'R',o.vs,col(o),'c',hr=o.hr)
p.write(c,base(o)+5.6,'aaltoliikettä','B' if o.font=='/C1' else 'R',o.vs,col(o),'c',hr=o.hr)
# ---------- p22: commutator, I2, black body labels, "punainen"
p=P(22)
o=p.text('Kommutattori'); c=centre(o); p.delete(o)
p.write(c,base(o),o.text.replace('Kommutattori','Kommutaattori'),'R',o.vs,col(o),'c',hr=o.hr)
white=at(p,3134,'O'); edge=H-white.bbox[3]
cut=[o for o in p.layer['D']['objs'] if o.kind=='path' and o.bbox[2]-o.bbox[0]<8 and 440<o.bbox[0]<470
     and H-o.bbox[3]<edge and H-o.bbox[1]>edge-0.5 and H-o.bbox[3]>182]
assert cut
p.lift(*cut)
k45=p.text('4500 K')
k45.fill='%.6f %.6f %.6f'%tuple(at(p,13554).sc)
shift_text(p,k45,dx=22.5,dy=3.6)
lam=[o for o in p.find(71,611,92,622,kind='path',layer='D') if o.bbox[2]-o.bbox[0]<12 and o.fill.startswith('0.07 0.41')]
assert len(lam)>=3
x0=min(o.bbox[0] for o in lam); top=min(H-o.bbox[3] for o in lam); w=max(o.bbox[2] for o in lam)-x0
scale(p,[at(p,n) for n in (13432,13554,13665)],1.0,(88.9,644.1),sy=0.68)
p.move(at(p,13348),dy=3.0)    # the I of the axis off the title
for o in lam: p.move(o,dx=(89.2-w/2)-x0,dy=615.4-top)
shift_text(p,p.text('punainen'),dy=-6.0)
# ---------- p23: minus and plus above the wires
p=P(23)
for o in [x for x in p.objs if x.kind=='text' and x.text in('\u2212','+') and 620<base(x)<640 and x.base[0]<200]:
    shift_text(p,o,dx=-4.2 if o.text=='\u2212' else 4.4,dy=-5.2)
# ---------- p24: "massaluku A", labels under the absorbers
p=P(24)
A=[o for o in p.find(108,752,116,764,kind='path',layer='D')]
assert A; mv(p,A,dx=2.4)
p.lift(*[p.text(n) for n in ('paperi','alumiini','lyijy')])
# ---------- p25: quark charges, interaction cards
p=P(25)
frac=[at(p,n) for n in (13182,13234,13286,13374,13408,13480,13521,13609,13643,13715,13768,13856,13890,13948,14000)]
mv(p,frac,dy=-3.4)
for o in [x for x in p.objs if x.kind=='text' and x.text=='vaikuttaa']:
    p.delete(o); p.write(o.base[0],base(o),'kohteet:','R',o.vs,col(o),hr=o.hr)
first=p.text('vaikuttaa') if False else [x for x in p.objs if x.kind=='text' and x.text=='vaikuttaa'][0]
second=p.text('kvarkit, gluonit')
g1,g2=p.text('vaikuttaa:'),p.text('massa (ja energia)')
p.delete(g1,g2)
p.write(g1.base[0],base(first),'kohteet:','R',first.vs,col(first),hr=first.hr)
p.write(g2.base[0],base(second),g2.text,'R',second.vs,col(second),hr=second.hr)
o=[x for x in p.objs if x.kind=='text' and x.text=='ääretön' and x.base[0]>g1.base[0]-5][0]
p.delete(o); p.write(o.base[0],base(o),'ääretön','R',second.vs,col(o),hr=second.hr)
o=p.text('Sähkömagneettinen'); c=centre(o)
p.write(c,base(o)+10.6,'vuorovaikutus','B' if o.font=='/C1' else 'R',o.vs,col(o),'c',hr=o.hr)
