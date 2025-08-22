# -*- coding: utf-8 -*-
"""
Created on Fri Aug  8 11:04:50 2025

@author: DICT
"""


prev = 0
for i in range(10):
    print(f"{i} | {prev} | {i + prev}")
    prev = i
    