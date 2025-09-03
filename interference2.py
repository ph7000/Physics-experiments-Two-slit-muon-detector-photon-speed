#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 24 19:13:24 2018

@author: paul
"""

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
    xL = -0.99 # the left most part of the screen for the model, in meters
    xR = 0.99 # and the right most coordinate, also in meters
    dx = 0.01 # meters (our readings from the paper)
    # now create an array of coordinates x running left to right ...
    i=xL
    x=arange(xL,xR,dx)
    
    # enter the distance to the screen and calculate theta
    L = 0.74 # meters
    theta = arctan(x/L) # in degrees 
    
    # enter your experimental values here
    wavelength = 652e-9 # meters
    d = 1.7e-6 # distance between the slits, in meters

    #nslits = 378000 #because of 600 slits per mm
    nslits=10
    psi = calculate_psi(nslits,theta,wavelength,d) #psi=phase shift

    plt.plot(x,abs(psi)**2)

    plt.title('interference (diffraction grating)')
    plt.xlabel('x (m)')
    plt.ylabel('intensity')
    
    plt.show()

main()