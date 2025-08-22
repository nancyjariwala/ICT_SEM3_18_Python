# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 08:46:56 2025

@author: DICT
"""


n = int(input("Enter a number: "))
isPrime = 1

for i in range(2,n+1):
    isPrime = 1
  
    for j in range(2,i):
        if i % j == 0:
            isPrime = 0
            break
        
    if isPrime:
        print(f"{i} is prime")
   
        
    

    