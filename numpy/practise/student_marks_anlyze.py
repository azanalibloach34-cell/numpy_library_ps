import numpy as np


marks=np.array([[80,70,90],
                [60,75,85],
                [90,88,92],
                [85,78,88]
                ])

print("the average of all over marks are:",np.mean(marks))
print("the highiest marks are:",np.max(marks))
index=np.where(marks==np.max(marks))
print("the index number of toper", index)
print("each student average is:",np.mean(marks,axis=1))

