"""
.ravel()=> views  
.flatten()==>copy

it  converts multi_deminsional array into 1d array
"""

import numpy as np

arr=np.array([[1,2,3],[4,5,6]])

print(arr.ravel())

print(arr.flatten())