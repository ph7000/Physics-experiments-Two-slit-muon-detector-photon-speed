#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Thu Dec  6 11:18:29 2018

@author: paul
"""

from numpy import *
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

timedif = array([80.,79.,75.,100.,105.])*1e-9 #seconds
sep = array([5.,4.,2.,11.,13.]) #meters

def fit(x,m,b):
    return m*x+b

params, covar = curve_fit(fit, sep, timedif)
print 'parameters = ', 1./params[0]

dparam = sqrt(diag(covar))
print dparam/params[0]**2

plt.plot(sep, timedif,marker='o',color='red',linestyle='none')
plt.plot(sep,fit(sep,params[0],params[1]),color='blue')
plt.show()