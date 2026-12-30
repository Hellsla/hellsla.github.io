from math import *
# 1 FY3
c,mv,T1,mj,T2,s0=4190,0.2000,45.0,0.0400,23.9,333e3
s=(c*mv*(T1-T2)-c*mj*(T2-0))/mj
print('s',s,(s-s0)/s0*100, 'luov',c*mv*(T1-T2),'jv',c*mj*T2)
print('ideal T2',(c*mv*T1-s0*mj)/(c*(mv+mj)))
print('ideal s with T2+0.3',(c*mv*(T1-23.6)-c*mj*23.6)/mj, 'wet ice 2g', (c*mv*(T1-25.2)-c*mj*25.2)/mj)
# 2 FY4
m=0.400; 
for name,F in [('leveä',[1.1,1.2,1.2]),('kapea',[1.2,1.1,1.2]),('leveä 2x',[2.3,2.4,2.3])]:
    mass = 0.4 if '2x' not in name else 0.8
    Fm=sum(F)/3; print(name,Fm,Fm/(mass*9.81))
# 3 FY5
L=[0.650,0.547,0.487,0.434,0.325]; f=[196,234,262,295,394]
x=[1/l for l in L]
n=len(x); xm=sum(x)/n; fm=sum(f)/n
b=sum((a-xm)*(b_-fm) for a,b_ in zip(x,f))/sum((a-xm)**2 for a in x); a0=fm-b*xm
ko=sum(a*b_ for a,b_ in zip(x,f))/sum(a*a for a in x)
print('x',[round(v,3) for v in x],'slope',b,a0,'origo',ko,'v',2*ko,'fL',[fi*l for fi,l in zip(f,L)])
# 4 FY6
U,R1,R2=4.5,150,330
I=U/(R1+R2); print('sarja',I*1000,I*R1,I*R2,'rinnan',U/R1*1000,U/R2*1000,(U/R1+U/R2)*1000,U**2/R1)
# 5 FY7
r=0.020; mu=4e-7*pi; Is=[0.5,1.0,1.5,2.0]; th=[20,34,46,54]
t=[tan(radians(a)) for a in th]
k=sum(i*v for i,v in zip(Is,t))/sum(i*i for i in Is)
print('tan',[round(v,3) for v in t],'k',k,'Bh',mu/(2*pi*r*k)*1e6,[mu*i/(2*pi*r)/v*1e6 for i,v in zip(Is,t)])
for d in (0.5,1.0): print('paluu',d, r/d*100,'%')
# 6 FY8
c={'tausta':98,'KCl':312,'paperi':297,'alumiini':108}
for k_,v in c.items(): print(k_,v/5,(v-98)/5,sqrt(v)/5)
# 1 FY3: jään mukana 2 g vettä (todellinen T2 ja siitä laskettu s)
cv=4190; Tw=(cv*0.2*45-333e3*0.038)/(cv*0.24); sw=(cv*0.2*(45-Tw)-cv*0.04*Tw)/0.04
print('markä jää', Tw, sw, (sw-333e3)/333e3*100)
