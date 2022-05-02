import pytest
from engine import *

def test_estimators():
    m=estimate(16,200000)
    for col,se in [('Pathwise','PW SE'),('Likelihood','LR SE')]:
        assert (abs(m[col]-m.Analytic)<5*m[se]).all()
    def price(s=100,v=.2):
        return call(s,.25,v)[0]
    assert (price(100.01)-price(99.99))/.02==pytest.approx(m.Analytic.Delta)
    assert (price(100.01)+price(99.99)-2*price())/.0001==pytest.approx(m.Analytic.Gamma)
    assert (price(v=.2001)-price(v=.1999))/.0002==pytest.approx(m.Analytic.Vega)

def test_ratios():
    spot=np.array([100.])
    _,d,g,h=call(spot,.25,.2)
    a,b=call(spot,.375,.2),call(spot,.75,.2)
    q,r,flag=ratios(g,h,a,b)
    assert not flag.any()
    assert np.allclose((q*a[2]+r*b[2])[[2,4]],g)
    assert np.allclose((q*a[3]+r*b[3])[[3,4]],h)
    assert ratios(g,h,a,a)[2][4,0]

@pytest.mark.parametrize("model",['GBM','Heston','Jumps'])
def test_books(model):
    a=simulate(model=model,n=300,fee=0)
    b=simulate(model=model,n=300,fee=10)
    assert np.allclose(a['Net'][0],a['Net'][1])
    assert (b['Fees']<0).all()
    assert np.allclose(sum(b[k] for k in ('Stock','Options','Liability','Fees')),b['Net'])
    assert np.allclose(a['Net'][0]+b['Fees'][0],b['Net'][0])
    assert np.isfinite(summary(b)).all().all()

def test_discrete():
    assert simulate(every=1)['Net'][0].std()<simulate(every=21)['Net'][0].std()
    with pytest.raises(ValueError):
        simulate(every=0)
