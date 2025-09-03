#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 27 10:44:43 2018

@author: paul heyden
"""

"""

Compute the probability that a muon survives to the surface of the Earth
as seen (a) non-relativistically, (b) relativistically

"""

import matplotlib.pyplot as plt
from numpy import *

h = 15.E3 # production height above the surface of the Earth, in meters
beta = 0.999 # normalized speed of muons with E=2.0GeV
p=0 #fraction of muons at the end
c=3e8 # speed of light

### ENTER THE MUON DECAY CONSTANT FROM YOUR DATA ANALYSIS
tau = 2.196*10e-6# muon lifetime (decay constant), in seconds, ...
# ... calculated from the previous python muon analysis

### NON-RELATIVISTIC CALCULATION

# put your code here
t=0
t=(h/(beta*c)) # Height (m) divided by speed as fraction of c is t.

p=exp(-t/tau) # Here 
print p
### RELATIVISTIC CALCULATION
gamma=0

# put your code here
gamma=(1-(beta)**2)**(-0.5)

p=exp(-t/(tau*gamma)) # The relativistic calculation is a stretching of ...
# ... t which is given by t/gamma .
print p # The new calculation for p is now printed (after the initial)