#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 17 09:04:33 2018

@author: paul
"""

from numpy import *
import matplotlib.pyplot as plt
import numpy as np
import array as arr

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
    x=arange(xL,xR,dx)
    
    # enter the distance to the screen and calculate theta
    L = 0.875 # meters
    theta = arctan(x/L) # in degrees 
    
    # enter your experimental values here
    wavelength = 633e-9 # meters
    d = 3.3e-5 # distance between the slits, in meters

    nslits = 2
    psi = calculate_psi(nslits,theta,wavelength,d)

    plt.plot(x,psi**2)

    plt.title('interference')
    plt.xlabel('x (m)')
    plt.ylabel('intensity')
    
    plt.show()

main()