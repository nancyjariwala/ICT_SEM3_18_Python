# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 08:34:07 2025

@author: DICT
"""


numbers = [45,75,31,101,150,90,180,35]

for i in numbers:
    if i > 150:
        break
    
    if i % 5 == 0:
        print(i)