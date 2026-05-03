import numpy as np

prices=np.array([100,200,300,400])

discount=10 # scalar

final_task=prices-(prices*discount/100)

print(final_task)