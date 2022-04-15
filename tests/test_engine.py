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

