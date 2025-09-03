#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 17 09:03:38 2018

@author: paul
"""

from numpy import *
import matplotlib.pyplot as plt

# Here is a selection of numpy tools helpful for this lab:
#   arange or linspace
#   arctan
#   exp
#   abs
# use Spyder's built-in help, the Python intro/crash course document, or
# the online numpy documentation if you need more details.

def calculate_psi(N,theta,wavelength,d):
# N is the number of sources (slits)
# d is the spacing between sources (slits)
    i = complex(0,1)
    psi = 0
    for n in range(N): # COMPLETE THE CODING BELOW
        psi = psi + exp(i*(n*2*pi*(d*sin(theta))/wavelength))

    return psi

def main():

    # specify the region on the screen to be simulated
    xL = -0.4 # the left most part of the screen for the model, in meters
    xR = 0.4 # and the right most coordinate, also in meters
    dx = 0.01 # meters
    # now create an array of coordinates x running left to right ...
    x = arange(xL,xR,dx)
    # enter the distance to the screen and calculate theta
    L = 0.875 # don't use the small angle approximation, even if valid
    
    # enter your experimental values here
    wavelength = 633e-9 # meters
    d = 3.3e-5 # distance between the slits, in meters
    w = 1.9e-6 # width of each slit, in meters
    theta = arctan(x/L)
    theta2 = arctan ((x+d)/L)
    
    # number of Huygen radiators to use in the slit...
    num = 10 # ...increase until the result does not change substantially
    
    # first calculate the wave at the screen from slit #1
    psi_1 = calculate_psi(num,theta,wavelength,w/num)
    
    # next, enter your code to calculate psi_2, the wave at the screen from slit #2
    i=complex(0,1)
    psi_2 = psi_1*exp(i*(2*pi*(d*sin(theta))/wavelength))
    
    # apply superposition to calculate the total wavefunction from both slits
    psi = psi_1 + psi_2
    
    plt.plot(x,abs(psi)**2)
    
    # scale the single slit intensity by a factor of 4 to show the diffractive ...
    #plt.plot(x,4.*abs(psi)**2) # ... envelope modulating the interference fringes
    
    plt.title('two slits')
    plt.xlabel('x (m)')
    plt.ylabel('intensity')

plt.show()

main()