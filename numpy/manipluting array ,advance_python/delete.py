"""
np.delete(array,index,axis=0)
flatern array
it creates copy


"""

import numpy as np

arr=np.array([10,20,30,40,50,60])

New_arr=np.delete(arr,2)

print(New_arr)