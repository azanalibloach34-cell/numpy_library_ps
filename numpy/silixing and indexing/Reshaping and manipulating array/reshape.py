"""
reshape(rows,column) specify new shape
"""

import numpy as np

arr=np.array([1,2,3,4,5,6])

reshaped=arr.reshape(2,3)

print(reshaped)