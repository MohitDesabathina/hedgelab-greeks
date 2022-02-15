"""Paired sampling error of policy differences, using the common simulated paths."""
import numpy as np
import pandas as pd
from scipy.stats import t


def paired(net, labels, baseline):
    net=np.asarray(net,dtype=float)
    if (net.ndim!=2 or net.shape[0]!=len(labels) or net.shape[1]<2 or
            len(set(labels))!=len(labels) or baseline not in labels or not np.isfinite(net).all()):
        raise ValueError("Use finite aligned simulations for every policy")
    base=net[labels.index(baseline)]
    # One paired observation per path. Compare replication quality and net
    # outcome separately so a positive P&L does not imply a better hedge.
    gain=np.abs(base)-np.abs(net)
    n=net.shape[1]
    center=gain.mean(axis=1)
    se=gain.std(axis=1,ddof=1)/np.sqrt(n)
    half=t.ppf(.975,n-1)*se
    return pd.DataFrame({
        "Mean P&L change":(net-base).mean(axis=1),
        "Mean error reduction":center,
        "Paired SE":se,"Low 95%":center-half,"High 95%":center+half,
        "Improved share":(gain>0).mean(axis=1),"Tied share":(gain==0).mean(axis=1)
    },index=pd.Index(labels,name="Policy")).drop(index=baseline)
