# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 08:38:18 2025

@author: DICT
"""


list1 = [10,20,30,40]
len = 4

for i in range(1,4):
    temp = list1[i]
    list1[i] = list1[len - i -1]
    list1[len - i -1] = temp

print(list1)