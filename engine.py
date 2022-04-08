import numpy as np
import pandas as pd
from scipy.special import ndtr

def call(s,t,v):
    a=v*np.sqrt(t)
    d=np.log(s/100)/a+a/2
    pdf=np.exp(-d*d/2)/np.sqrt(2*np.pi)
    return s*ndtr(d)-100*ndtr(d-a),ndtr(d),pdf/(s*a),s*pdf*np.sqrt(t)

def estimate(seed,n=100000):
    z=np.random.default_rng(seed).standard_normal(n)
    s,v,t=100.,.2,.25
    a=v*np.sqrt(t)
    terminal=s*np.exp(a*z-a*a/2)
    payoff=np.maximum(terminal-100,0)
    u=t-1/252
    interim=s*np.exp(v*np.sqrt(u)*z-v*v*u/2)
    pw=[(terminal>100)*terminal/s,call(interim,t-u,v)[2]*(interim/s)**2,
        (terminal>100)*terminal*(np.sqrt(t)*z-v*t)]
    lr=[payoff*z/(s*a),payoff*(z*z-1-a*z)/(s*a)**2,payoff*((z*z-1)/v-z*np.sqrt(t))]
    rows=[]
    for name,x,y,val in zip(['Delta','Gamma','Vega'],pw,lr,call(s,t,v)[1:]):
        rows.append([name,val,x.mean(),x.std(ddof=1)/np.sqrt(n),y.mean(),y.std(ddof=1)/np.sqrt(n)])
    return pd.DataFrame(rows,columns=['Greek','Analytic','Pathwise','PW SE','Likelihood','LR SE']).set_index('Greek')

def paths(seed,n,model):
    if model not in ('GBM','Heston','Jumps'):
        raise ValueError
    rng=np.random.default_rng(seed)
    v=np.full((64,n),.04)
    z=rng.normal(size=(63,n))
    dt=1/252
    if model=='Heston':
        shock=-.6*z+.8*rng.normal(size=z.shape)
        for i in range(63):
            v[i+1]=np.maximum(v[i]+2*(.04-v[i])*dt+.32*np.sqrt(v[i]*dt)*shock[i],0)
    move=np.sqrt(v[:-1]*dt)*z-.5*v[:-1]*dt
    if model=='Jumps':
        count=rng.poisson(2*dt,size=z.shape)
        move+=-.04*count+.1*np.sqrt(count)*rng.normal(size=z.shape)-2*dt*np.expm1(-.04+.005)
    return np.vstack((np.full(n,100.),100*np.exp(move.cumsum(0)))),np.maximum(np.sqrt(v),.05)

names=['Delta','Band','Delta + gamma','Delta + vega','All three']

def ratios(g,h,a,b):
    # Option dollar gamma-to-vega conversion differs by expiry.
    det=a[2]*b[3]-a[3]*b[2]
    def divide(x,d):
        return np.divide(x,d,where=abs(d)>1e-10,out=np.zeros_like(g))
    zero=g*0
    q=np.stack([zero,zero,divide(g,a[2]),divide(h,a[3]),divide(g*b[3]-h*b[2],det)])
    r=np.stack([zero]*4+[divide(h*a[2]-g*a[3],det)])
    flags=(abs(q)>8)|(abs(r)>8)
    flags[2]|=abs(a[2])<=1e-10
    flags[3]|=abs(a[3])<=1e-10
    flags[4]|=abs(det)<=1e-10
    return q.clip(-8,8),r.clip(-8,8),flags

def simulate(seed=16,fee=5,every=3,model="GBM",n=2000):
    if not 1<=every<=63 or fee<0:
        raise ValueError
    s,v=paths(seed,n,model)
    x,q,r,stock,opt,cost,flags=np.zeros((7,5,n))
    rate=fee/10000
    for i in range(64):
        spot=s[i]
        t=(63-i)/252
        a=call(spot,t+.125,v[i])
        b=call(spot,t+.5,v[i])
        if i:
            stock+=x*(spot-s[i-1])
            opt+=q*(a[0]-pa)+r*(b[0]-pb)
        pa,pb=a[0],b[0]
        if i==63:
            cost+=rate*(abs(x)*spot+abs(q)*pa+abs(r)*pb)
            break
        if i%every:
            continue
        _,delta,g,h=call(spot,t,v[i])
        nq,nr,alert=ratios(g,h,a,b)
        flags+=alert
        nx=delta-nq*a[1]-nr*b[1]
        width=np.cbrt(1.5*rate*g*g*spot)
        nx[1]=np.clip(x[1],delta-width,delta+width)
        cost+=rate*(abs(nx-x)*spot+abs(nq-q)*pa+abs(nr-r)*pb)
        x,q,r=nx,nq,nr
    short=call(100,.25,.2)[0]-np.maximum(s[-1]-100,0)
    return {'Liability':np.broadcast_to(short,stock.shape),'Stock':stock,'Options':opt,
        'Fees':-cost,'Net':short+stock+opt-cost,'Guard events':flags}

def summary(data):
    net=data['Net']
    return pd.DataFrame({'Mean':net.mean(1),'Error SD':net.std(1,ddof=1),'5th percentile':np.percentile(net,5,axis=1),
        'Cost':-data['Fees'].mean(1),'Guard events':data['Guard events'].sum(1)},index=names)
