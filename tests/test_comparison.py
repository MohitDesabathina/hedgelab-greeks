import numpy as np
import pytest
from comparison import paired

def test_aligned_differences():
    p=np.array([[1,-2,4,-6],[1,1,2,-3]],float)
    a=paired(p,["A","B"],"A").iloc[0]
    b=paired(p,["A","B"],"B").iloc[0]
    assert a["Mean error reduction"]==pytest.approx(1.5)
    assert a["Paired SE"]==pytest.approx(np.std([0,1,2,3],ddof=1)/2)
    assert a["Improved share"]==.75 and a["Tied share"]==.25
    assert a["Low 95%"]==pytest.approx(-b["High 95%"])
    assert a["Mean P&L change"]==pytest.approx(-b["Mean P&L change"])
    p[1]=p[0]
    z=paired(p,["A","B"],"A").iloc[0]
    assert z["Tied share"]==1 and z["High 95%"]==0
    p[0,0]=np.nan
    with pytest.raises(ValueError):
        paired(p,["A","B"],"A")
