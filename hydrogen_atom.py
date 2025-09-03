#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Thu Nov  1 10:20:30 2018

@author: paul
"""

from numpy import *
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

lambd=array([.41026,.48034,.87085])*(1E-6)
one_over_lambda = 1/lambd
n_initial = array([5.,4.,3.])
n_squared=1./(n_initial)**2
print n_squared

electron=1.6E-19
epsilon_naught=8.85E-12
c=3.0E8
h=6.63E-34

def fit(x,m,b):
    return (m*x-b)

params, covar = curve_fit(fit, n_squared, one_over_lambda,sigma=0.1*ones(3))
print 'parameters = ', params

print sqrt(params[0]/params[1])

plt.plot(n_squared,one_over_lambda,marker='o',color='red',linestyle='none')
plt.plot(n_squared,fit(n_squared,params[0],params[1]),color='blue')
plt.show()

radius=-(1./params[0])*electron**2/(h*c*8*pi*epsilon_naught)
print radius

print h*c*one_over_lambda/electron