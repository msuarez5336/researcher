"""Worked margin examples on XSP. Spot 7,418.97 and VIX 15.43 on 2026-12-28 (FRED). 30 days, flat volatility, zero rate and dividends. PM uses IBKR published stresses: -8% to +6%, IV x0.25 to x1.75."""
from math import log,sqrt,exp,erf
N=lambda x:.5*(1+erf(x/sqrt(2)))
def bs(s,k,t,v,cp,r=.0):
    if t<=0: return max(0,(s-k)*cp)
    d=(log(s/k)+(r+v*v/2)*t)/(v*sqrt(t)); return cp*(s*N(cp*d)-k*exp(-r*t)*N(cp*(d-v*sqrt(t))))
S=741.897; T=30/365; V=.1543
legs={'short put 705':[(705,-1,-1)],'put spread 705/690':[(705,-1,-1),(690,-1,1)],
'condor 690/705/780/795':[(705,-1,-1),(690,-1,1),(780,1,-1),(795,1,1)],'strangle 705/780':[(705,-1,-1),(780,1,-1)]}
def val(L,s,v): return sum(q*bs(s,k,T,v,cp) for k,cp,q in L)*100
def naked(k,cp):
    otm=max(0,(S-k) if cp<0 else (k-S)); floor=.10*(k if cp<0 else S)
    return max(.15*S-otm,floor)*100+bs(S,k,T,V,cp)*100
for n,L in legs.items():
    credit=-val(L,S,V); worst=min(val(L,S*(1+m),V*f)-val(L,S,V) for m in [-.08+.14*i/9 for i in range(10)] for f in(.25,1,1.75))
    sh=[(k,cp) for k,cp,q in L if q<0]
    if len(L)==1: reg=naked(*sh[0])
    elif n.startswith('strangle'):
        a=[naked(*x) for x in sh]; i=a.index(max(a)); o=sh[1-i]; reg=a[i]+bs(S,o[0],T,V,o[1])*100
    else: reg=1500
    print(f"{n:26} credit {credit:6.0f} regT gross {reg:7.0f} net {reg-credit:7.0f}  PM maint(model) {-worst:6.0f} init x1.1 {-worst*1.1:6.0f}")
for n,m,i in [('SPX',100,741897/7418.97*0+7418.97)]: print(n,m*i)
print('ES',50*7418.97,'MES',5*7418.97,'XSP',100*741.897, 'ES margin %',28359/(50*7418.97))
