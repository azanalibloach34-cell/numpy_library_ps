import numpy as np

arr=np.array([[10,20,30],[40,50,60]])

new_arr=np.insert(arr,0,[5,6,3],axis=0)

print(new_arr)
