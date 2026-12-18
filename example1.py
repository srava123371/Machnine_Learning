import numpy as np
arr=np.array(["shoes","shirts","pants"])
prices=np.array([100,200,300])
res=prices+(prices*10/100)
for name,price in zip(arr,res):
    print(f"{name} : {price}")



