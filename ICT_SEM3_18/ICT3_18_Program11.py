# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 08:26:54 2025

@author: DICT
"""

n = int(input("Enter a number: "))
sum = 0

for i in range(1,n + 1):
    sum = sum + i
    
print(f"Sum of numbers are ${sum}")