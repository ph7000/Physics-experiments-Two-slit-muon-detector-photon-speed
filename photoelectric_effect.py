#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 25 10:29:01 2018

@author: paul
"""

from numpy import *
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

lambd = array([436.,546.,589.,632.])
lambd=lambd*1e-9
freq = 1./lambd
print freq

stopvolt = array([0.600,0.585,0.380,0.145])

e=1.6e-19
c=3e8

def fit(x,m,b):
    return (m*x-b)/e

params, covar = curve_fit(fit, freq, stopvolt,sigma=0.1*ones(4))
print 'parameters = ', params

print params[0]/c
print params[1]

plt.plot(freq,stopvolt,marker='o',color='red',linestyle='none')
plt.plot(freq,fit(freq,params[0],params[1]),color='blue')
plt.show()

#intensity 1 (low) for first filter 
voltage1=[600, 238, 47]          #mV
current1=[0, 1, 2]               #nA

#intensity 2 (medium) for first filter
voltage2=[826, 624, 512, 437]    #mV
current2=[0, 1, 2, 3]            #nA

fig=plt.figure()
fig.suptitle('Current vs. Voltage ', fontsize=20)
plt.xlabel('Voltage (mV)', fontsize=18)
plt.ylabel('Current (nA)', fontsize=16)
plt.plot(voltage1, current1, marker='o', color='blue',linestyle='none' )
plt.plot(voltage2, current2, marker='o', color='green', linestyle='none')
plt.show()

#vStops
Vstop_436=600
Vstop_546=585
Vstop_589=380
Vstop_632=145