#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  5 21:21:58 2018

@author: paul
"""

import matplotlib.pyplot as plt
from numpy import *
from numpy.polynomial.hermite import *
from math import factorial

# constants (non-dimensional; do not change)
m = 1. # mass
hbar = 1. # hbar
L = 10. # width of the region for the numerical solution and/or display
k = 1. # spring constant

omega = sqrt(k/m)

def eigenfunction(x,n): # don't worry about these details

    constants = 1./sqrt(2.**n * factorial(n)) * (m*omega/pi/hbar)**0.25
    gaussian = exp(-1.*m*omega*x**2/2./hbar)
    c = zeros(n + 1)
    c[-1] = 1
    hermitepolynomial = hermval(sqrt(m*omega/hbar)*x, c)

    return constants*gaussian*hermitepolynomial

# define the x coordinate array to span the range x=0 to x=L/2 (see note below)
x_a = 0. # start from the center of the potential
x_b = L/2. # end at this value of x
n_x = 5001 # the number of x values to use in the calculation
dx = (x_b - x_a)/(n_x - 1) # spacing of x values
x = arange(x_a,x_b+0.5*dx,dx) # array of x values, from x_a to x_b inclusive

n = 2 # quantum number
psi = eigenfunction(x,n) # do the analytic calculation
# note: you need to increase x_b as you increase n

plt.plot(x,psi,color='red')

plt.ylim([-1.5,1.5]) # set the y-axis limits to +/-1.5

plt.xlabel('x') # label the x-axis
plt.ylabel('wavefunction') # label the y-axis
plt.plot(x,0.*x,color='green') # draw a line at y=0
plt.show() # make the graph appear