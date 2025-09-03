#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  5 21:16:28 2018

@author: paul
"""

import matplotlib.pyplot as plt
from numpy import *

### constants (non-dimensional; do not change)
m = 1. # mass
hbar = 1. # hbar
L = 1. # the full width of the square well potential

def potential(x):

    # particle-in-a-box problem:
    # The infinite potential walls at abs(x) = L/2 does not have to be coded
    # because the numerical solution method is only applied inside the box.
    # So, all we have to do is return the value V=0

    return 0.

    
def solve(x,psi,dpsidx, E):

    dx = x[1] - x[0]    # spacing between t values
    i_f = x.size - 1    # the index of the last entry in the array "t"

    i = 0 # corresponds to the initial time
    while (i < i_f):
        dpsidx[i+1] = dpsidx[i] + 2*m*(potential(x[i])-E)*psi[i]/(hbar**2)*dx
        psi[i+1] = psi[i] + dpsidx[i]*dx
        i = i + 1

    return psi, dpsidx
    ### 2.1 Update equations
    #CODE THIS (refer to newton.py as needed)

### 2.2 Initial conditions

#CODE THIS: define the x coordinate array
x_a=0.0
x_b=L/2
n_x = 10001 # set the number of elements in the array
dx = (x_b - x_a)/(n_x - 1) 

x = arange(x_a,x_b+0.5*dx,dx)

#CODE THIS: create arrays for the wavefunction (psi) and its derivative (dpsidx)
psi = zeros(x.size) # position
dpsidx = zeros(x.size) # velocity

#CODE THIS: specify the initial values for psi and dpsidx at x_a = 0

psi[0] = 5.0 # initial position, in meters (ENTER A VALUE)
dpsidx[0] = 0.0 # initial velocity, in m/s (ENTER A VALUE)

# now everything is ready for the calculation of the solution for z(t)

E = 10. # nothing special about this value
psi, dpsidx = solve(x,psi,dpsidx,E) # compute the numerical solution

plt.plot(x,psi) # create the plot of psi(x)

plt.xlabel('x') # label the x-axis
plt.ylabel('wavefunction') # label the y-axis
plt.plot(x,0.*x,color='green') # draw a horizontal line at y=0
plt.show() # make the graph appear

### 2.3 The energy problem

#CODE THIS: create an array E containing values for the energy over some range
dE=(hbar**2)/(2.0*m)*(pi/L)*(pi/L)
E_i=0
E_f=(hbar**2)/(2.0*m)*(6*pi/L)**2
E = arange(E_i, E_f+0.6*dE, 0.1*dE)

print E

psi_b = zeros(E.size) # use this array to store the value of psi(x_b) for each E

for i in arange(E.size):
    psi, dpsidx =solve(x, psi, dpsidx, E[i])
    # CODE THIS: compute psi for E[i]
    # Python tip:
    #   index an array with "-1" to access the last value
    psi_b[i] = psi[-1] # store the value of psi(x_b)

plt.plot(E,psi_b) # create the plot of psi(x_b) versus E

### only values of E for which psi(x_b) = 0 will correspond to...
### ...true eigenfunctions of the particle in a box problem.

### note: instead of the graph, you may find it easier to simply print out
### the values of psi_b and E to determine the eigenvalues

plt.plot(E,0.*E,color='green') # draw a line at y=0
plt.xlabel('energy') # label the x-axis
plt.ylabel('wavefunction at x=L/2') # label the y-axis
plt.show() # make the graph appear