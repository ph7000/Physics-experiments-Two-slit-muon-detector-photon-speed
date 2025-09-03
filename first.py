# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

from numpy import *
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

times = array([0.,1.,2.,3.,4.,5.])
heights = array([10.,9.8,9.2,8.4,7.0,5.5])

plt.plot(times,heights,marker='o',color='green',linestyle='none')
plt.show()

def constvel(t,v_o,x_o,a):
    return x_o + v_o*t+0.5*a*t**2

params, covar = curve_fit(constvel, times, heights,sigma=0.1*ones(6))
print 'parameters = ', params

plt.plot(times,heights,marker='o',color='red',linestyle='none')
plt.plot(times,constvel(times,params[0],params[1],params[2]),color='blue')
plt.show()