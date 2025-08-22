# -*- coding: utf-8 -*-
"""
Created on Fri Aug  8 11:44:08 2025

@author: DICT
"""


def split_reverse(lst):
    chunk_size = len(lst) // 3  
    return [lst[i:i+chunk_size][::-1] for i in range(0, len(lst), chunk_size)]

print(split_reverse([1, 2, 3, 4, 5, 6, 7, 8, 9]))
