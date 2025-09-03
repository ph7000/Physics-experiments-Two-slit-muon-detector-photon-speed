#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 27 10:48:25 2018

@author: paul
# """

# """

# Program to histogram and then fit muon decay data to an exponential decay law

# """

import matplotlib.pyplot as plt
from numpy import *
from scipy.optimize import curve_fit

def extractdata(): # READ AND PROCESS THE DATA FILE TO EXTRACT DECAY EVENTS

    # the name "deltaT" used below refers to the time difference between the
    # pulse that marks the muon's arrival and the pulse that marks its demise.

    # open the data file; 'r' is for 'read only'
    muonfile = open('muon_042012_88hrs.data', 'r')

    ndecays = 0 # a variable used to keep track of the number of decays
    deltaT = zeros(5000) # create a 5000 element array filled with zeros

    for line in muonfile: # for each line in the data file...
        # ...get the entry in the first [0] column and convert it to an integer
        data = int(line.split(' ')[0])
        if (data < 40000): # if the value indicates a decay occurred...
            deltaT[ndecays] = data # ...then load the data into the array
            ndecays = ndecays + 1 # ...and increment the number of decays

    # convert from ns to microseconds and resize the array to the actual...
    # ...number of decays found in the file
    deltaT = deltaT[0:ndecays]*1.E-3

    print('number of decays found = ', ndecays)
    muonfile.close() # close the data file

    return deltaT

# call the module defined above to get the muon decay data
deltaT = extractdata()

# add code below to produce a histogram, and then do a fit
