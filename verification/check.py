#!/usr/bin/env python3
"""Hermite recursion for the damped logical zero, with explicit truncations."""
import math
import numpy as np

def mass(tau):
    k=round(1/tau)
    x=np.arange(-35,36)*2*math.sqrt(math.pi)
    a=np.exp(-x*x/2)/math.pi**.25
    b=x*math.sqrt(2)*a
    co=[a.sum(),b.sum()]
    for j in range(2,12*k):
        a,b=b,math.sqrt(2/j)*x*b-math.sqrt((j-1)/j)*a
        co.append(b.sum())
    weights=np.array(co)**2*np.exp(-2*tau*np.arange(len(co)))
    return weights[:k+1].sum()/weights.sum()

for tau in [.02,.01,.005]:
    y=mass(tau)
    print(tau,y)
    assert abs(y-(1-math.exp(-2)))<.02
    assert abs(y-(1-math.exp(-1)))>.2
