#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Oct  3 23:48:03 2018

@author: paul
"""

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

nbins=20

# add code below to produce a histogram, and then do a fit
#Graph 1 
counts, edges, patches = plt.hist(deltaT, bins=nbins)
counts, edges, patches = plt.hist(deltaT, bins=nbins, log=True, color='blue')


time = edges[0:nbins]+.5*(edges[1]-edges[0])


#exponential decay law
def my_fit_function(t,x,b):
    #b = -(1/T)
    #x = arrange(ndecays)
    #c = constant 
    return (x*(exp(b*t)))

#curve fitting 
params, covar = curve_fit(my_fit_function, time, counts)

plt.plot(time,counts) 
plt.plot(time, my_fit_function(time, params[0], params[1]))
plt.show()

print params 

print "Tau value (muon lifetime) equals", (1/params[1])*(-1)

#background count rate unrelated to muon decay events evidenced 
#by the fact that data doesn't approach zero (as a typical exponential function does)
#to account for this, add a constant to the model as a parameter 

##Do we actually need to add a constant to our curve fit?? Or is the question 
#just asking what we should do? 