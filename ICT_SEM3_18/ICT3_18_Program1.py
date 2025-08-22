# -*- coding: utf-8 -*-
"""
Created on Fri Aug  8 10:45:57 2025

@author: DICT
"""


def calculate(a,b):
    product = a * b
    
    if product > 1000:
        return a + b
    
    else:
        return product
    
a = int(input("Enter number 1 : "))
b = int(input("Enter number 2 : "))
cal = calculate(a,b)
print(cal)
