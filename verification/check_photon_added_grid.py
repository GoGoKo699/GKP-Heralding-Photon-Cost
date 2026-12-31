from math import exp, factorial, pi, sqrt
import numpy as np
for l in (1,2,4):
    c=.001
    radius=np.sqrt(c*(np.arange(60)+.5)/60)
    z=sqrt(l/2)+radius[:,None]*np.exp(2j*pi*np.arange(100)/100)
    r=abs(z)**2
    value=2**(l+1)/factorial(l)*np.mean(r**l*np.exp(-2*r))
    peak=2*l**l*exp(-l)/factorial(l)
    assert .995*peak<value<=peak
    print(l,round(value,6),round(peak,6))
