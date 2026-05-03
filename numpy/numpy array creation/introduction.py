# without numpy very slow and hard
#  a=[32.5,31.8, 33.0,35.2, 45, 36.6,]
# total=0
# for temp in a :
#     total+=temp
# average= total/len(a)
# print(average)
    
    
# with numpy
import numpy as np
a=np.array([32.5,31.8,33.0,35.2,36.6,])
average=np.mean(a)
print(average)