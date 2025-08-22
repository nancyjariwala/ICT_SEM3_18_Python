# -*- coding: utf-8 -*-
"""
Created on Fri Aug  8 11:27:29 2025

@author: DICT
"""


a = [10,30,50,70,90,110]
b = [20,40,60,80,100]
c = []

for i in range(len(a)):
    if i % 2 != 0:
        c.append(a[i])

for i in range(len(b)):
    if i % 2 == 0:
        c.append(b[i])
        
print(c)