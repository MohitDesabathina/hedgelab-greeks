import numpy as np
import pandas as pd
from scipy.special import ndtr

def call(s,t,v):
    a=v*np.sqrt(t)
    d=np.log(s/100)/a+a/2
    pdf=np.exp(-d*d/2)/np.sqrt(2*np.pi)
    return s*ndtr(d)-100*ndtr(d-a),ndtr(d),pdf/(s*a),s*pdf*np.sqrt(t)

