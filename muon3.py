#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Oct  3 21:53:09 2018

@author: paul
"""

"""

Compute the probability that a muon survives to the surface of the Earth
as seen (a) non-relativistically, (b) relativistically

"""

import matplotlib.pyplot as plt
from numpy import *

h = 15e3 # production height above the surface of the Earth, in meters
beta = 0.999 # normalized speed of muons with E=2.0GeV
gamma = (1/(1-(beta**2))**.5)
### ENTER THE MUON DECAY CONSTANT FROM YOUR DATA ANALYSIS
tau = 2.237e-6# muon lifetime (decay constant), in seconds

t = h/(beta*(3.E8)) #Time in lab frame for muons to reach earth

### NON-RELATIVISTIC CALCULATION
p_nr = exp(-t/tau)
print(p_nr)

# put your code here

### RELATIVISTIC CALCULATION
p_r = exp(-t/(tau*gamma))
print(p_r) 
# put your code here
# best observed model is relativistic 